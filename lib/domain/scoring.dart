import 'package:flutter/foundation.dart';

import 'skill.dart';
import 'test_pack.dart';

/// One answered (or skipped) question.
@immutable
class Attempt {
  const Attempt({
    required this.questionNumber,
    required this.chosenIndex,
    required this.correctIndex,
    required this.part,
    required this.skill,
    required this.timeSpent,
    this.changedAnswer = false,
  });

  final int questionNumber;

  /// Null means left blank. TOEIC does not penalise a wrong guess, so a
  /// blank is strictly worse than a guess — the app says so after the test.
  final int? chosenIndex;

  final int correctIndex;
  final Part part;

  /// Null when nobody has said what the question tested: correct answers in
  /// a test logged from elsewhere, and mistakes the learner chose not to
  /// classify. Never guessed, because a guess would show up as a weakness.
  final Skill? skill;

  /// How long the learner spent on this question. The single most useful
  /// number in Part 7, where people fail on the clock rather than on
  /// comprehension.
  final Duration timeSpent;

  /// Whether they switched answers. Worth surfacing: on TOEIC, second
  /// guesses on vocabulary questions are usually worse.
  final bool changedAnswer;

  bool get isCorrect => chosenIndex == correctIndex;
  bool get isBlank => chosenIndex == null;
}

/// How a raw score maps to the reported 5–495 scale.
///
/// ETS does not publish a conversion and equates every form separately, so
/// this can only ever be an estimate. It interpolates between the reference
/// points GlobalExam publishes (global-exam.com, "bảng quy đổi điểm TOEIC").
/// PREP's published example of 70 correct = 360 in Listening agrees; its
/// Reading examples run up to ~30 points higher than this curve, which is
/// about the uncertainty [band] shows.
abstract final class ScoreScale {
  static const _listening = <(int, int)>[
    (0, 5),
    (27, 60),
    (33, 110),
    (56, 275),
    (75, 390),
    (89, 470),
    (93, 495),
    (100, 495),
  ];

  static const _reading = <(int, int)>[
    (0, 5),
    (39, 110),
    (63, 275),
    (83, 390),
    (95, 470),
    (100, 495),
  ];

  static int listening(int rawCorrect) => _scale(_listening, rawCorrect);
  static int reading(int rawCorrect) => _scale(_reading, rawCorrect);

  /// Linear between reference points, rounded to TOEIC's 5-point steps.
  static int _scale(List<(int, int)> points, int rawCorrect) {
    final raw = rawCorrect.clamp(0, 100);
    for (var i = 1; i < points.length; i++) {
      final (toRaw, toScore) = points[i];
      if (raw > toRaw) continue;
      final (fromRaw, fromScore) = points[i - 1];
      final t = (raw - fromRaw) / (toRaw - fromRaw);
      return ((fromScore + (toScore - fromScore) * t) / 5).round() * 5;
    }
    return points.last.$2;
  }

  /// The honest reading of a practice score is a range, not a point.
  static (int low, int high) band(int scaled) =>
      ((scaled - 25).clamp(5, 495), (scaled + 25).clamp(5, 495));
}

/// What a learner got wrong, grouped so they know what to do tomorrow.
@immutable
class SkillBreakdown {
  const SkillBreakdown({
    required this.skill,
    required this.correct,
    required this.total,
    required this.averageTime,
  });

  final Skill skill;
  final int correct;
  final int total;
  final Duration averageTime;

  int get wrong => total - correct;
  double get accuracy => total == 0 ? 0 : correct / total;

  /// How many scaled points are realistically sitting here.
  ///
  /// Roughly five scaled points per raw question, which is what makes a
  /// weakness worth acting on: "Part 5 word form is costing you ~30 points"
  /// is a reason to spend a week on it.
  int get pointsAvailable => wrong * 5;
}

/// The result of one test.
@immutable
class TestResult {
  const TestResult({
    required this.packId,
    required this.takenAt,
    required this.attempts,
    required this.duration,
    required this.wasExamMode,
  });

  final String packId;
  final DateTime takenAt;
  final List<Attempt> attempts;
  final Duration duration;

  /// Scores from practice mode are not comparable to exam mode, so they are
  /// labelled rather than quietly mixed into the same trend line.
  final bool wasExamMode;

  Iterable<Attempt> get _listening =>
      attempts.where((a) => a.part.section == Section.listening);

  Iterable<Attempt> get _reading =>
      attempts.where((a) => a.part.section == Section.reading);

  int get listeningRaw => _listening.where((a) => a.isCorrect).length;
  int get readingRaw => _reading.where((a) => a.isCorrect).length;

  int get listeningScore => ScoreScale.listening(listeningRaw);
  int get readingScore => ScoreScale.reading(readingRaw);
  int get totalScore => listeningScore + readingScore;

  (int, int) get totalBand {
    final (listenLow, listenHigh) = ScoreScale.band(listeningScore);
    final (readLow, readHigh) = ScoreScale.band(readingScore);
    return ((listenLow + readLow), (listenHigh + readHigh));
  }

  int get correctCount => attempts.where((a) => a.isCorrect).length;
  int get blankCount => attempts.where((a) => a.isBlank).length;

  List<Attempt> get mistakes =>
      attempts.where((a) => !a.isCorrect).toList(growable: false);

  /// (correct, total) for each part that appears in this test.
  Map<Part, (int, int)> byPart() => {
    for (final part in Part.values)
      if (attempts.any((a) => a.part == part))
        part: (
          attempts.where((a) => a.part == part && a.isCorrect).length,
          attempts.where((a) => a.part == part).length,
        ),
  };

  Map<Skill, SkillBreakdown> bySkill() {
    final grouped = <Skill, List<Attempt>>{};
    for (final attempt in attempts) {
      final skill = attempt.skill;
      if (skill == null) continue;
      grouped.putIfAbsent(skill, () => []).add(attempt);
    }
    return {
      for (final entry in grouped.entries)
        entry.key: SkillBreakdown(
          skill: entry.key,
          correct: entry.value.where((a) => a.isCorrect).length,
          total: entry.value.length,
          averageTime: _mean(entry.value),
        ),
    };
  }

  /// Weaknesses worth acting on, worst first.
  ///
  /// Ranked by points lost rather than by accuracy, because a 40% score on a
  /// three-question skill is noise while a 70% score on thirty questions is
  /// where the exam is actually won. [minimumQuestions] keeps tiny samples
  /// from being presented as a diagnosis.
  List<SkillBreakdown> weaknesses({int minimumQuestions = 3, int take = 5}) {
    final ranked =
        bySkill().values
            .where((b) => b.total >= minimumQuestions && b.wrong > 0)
            .toList()
          ..sort((a, b) {
            final byPoints = b.pointsAvailable.compareTo(a.pointsAvailable);
            return byPoints != 0 ? byPoints : a.accuracy.compareTo(b.accuracy);
          });
    return ranked.take(take).toList(growable: false);
  }

  /// Questions that ate the clock: slow *and* wrong.
  ///
  /// Slow-and-right is fine in practice mode; slow-and-wrong is the pattern
  /// that makes people run out of time in Part 7 and lose the easy questions
  /// at the end.
  List<Attempt> timeSinks({Duration threshold = const Duration(seconds: 75)}) {
    final slow =
        attempts.where((a) => !a.isCorrect && a.timeSpent >= threshold).toList()
          ..sort((a, b) => b.timeSpent.compareTo(a.timeSpent));
    return slow;
  }

  /// Whether the learner ran out of time, inferred from a run of blanks at
  /// the end of Reading rather than from the clock — which is how it
  /// actually shows up on a real answer sheet.
  bool get ranOutOfTime {
    final reading = _reading.toList()
      ..sort((a, b) => a.questionNumber.compareTo(b.questionNumber));
    if (reading.length < 10) return false;
    final tail = reading.sublist(reading.length - 10);
    return tail.where((a) => a.isBlank).length >= 5;
  }

  static Duration _mean(List<Attempt> attempts) {
    if (attempts.isEmpty) return Duration.zero;
    final total = attempts.fold(
      0,
      (sum, a) => sum + a.timeSpent.inMilliseconds,
    );
    return Duration(milliseconds: total ~/ attempts.length);
  }

  /// Builds a result from an answer sheet and the pack it was taken against.
  factory TestResult.from({
    required TestPack pack,
    required Map<int, int?> answers,
    required Map<int, Duration> times,
    required Duration duration,
    required bool wasExamMode,
    Set<int> changed = const {},
    DateTime? takenAt,
  }) {
    return TestResult(
      packId: pack.id,
      takenAt: takenAt ?? DateTime.now(),
      duration: duration,
      wasExamMode: wasExamMode,
      attempts: [
        for (final question in pack.questions)
          Attempt(
            questionNumber: question.number,
            chosenIndex: answers[question.number],
            correctIndex: question.correctIndex,
            part: question.part,
            skill: question.skill,
            timeSpent: times[question.number] ?? Duration.zero,
            changedAnswer: changed.contains(question.number),
          ),
      ],
    );
  }
}
