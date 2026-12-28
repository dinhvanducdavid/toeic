import 'package:flutter/foundation.dart';

import 'scoring.dart';
import 'skill.dart';

/// A test taken somewhere else — another platform, a book, on paper — logged
/// here for analysis.
///
/// The app does not need the questions to do the valuable part. Given which
/// numbers were wrong and what kind of mistake each one was, it can produce
/// the whole weakness picture, the pacing picture and the review schedule.
///
/// Self-classification is not a compromise forced by not having the content;
/// it is the better design. Naming your own error is the step that makes a
/// mistake stick, and an auto-tagged answer sheet quietly removes it. For a
/// 900+ candidate this is 15–25 questions, which is a few minutes well spent.
@immutable
class LoggedTest {
  const LoggedTest({
    required this.id,
    required this.sourceName,
    required this.takenAt,
    required this.mistakes,
    this.listeningRaw,
    this.readingRaw,
    this.duration,
    this.note = '',
  });

  final String id;

  /// Where the test came from, in the learner's own words. Kept so trends
  /// can be read per source — difficulty varies a lot between publishers,
  /// and mixing them into one line would be misleading.
  final String sourceName;

  final DateTime takenAt;

  final List<LoggedMistake> mistakes;

  /// Correct counts, if the source reported them. Optional: a learner who
  /// only has a list of wrong numbers still gets the full skill analysis,
  /// just not a score estimate.
  final int? listeningRaw;
  final int? readingRaw;

  final Duration? duration;
  final String note;

  bool get hasScore => listeningRaw != null && readingRaw != null;

  int? get totalScore => hasScore
      ? ScoreScale.listening(listeningRaw!) + ScoreScale.reading(readingRaw!)
      : null;

  /// Turns the log into the same [TestResult] a full in-app test produces,
  /// so every downstream screen — weaknesses, pacing, review — works
  /// identically whether the test was taken here or elsewhere.
  ///
  /// Questions not logged as mistakes are treated as correct, which is what
  /// the learner is asserting by not logging them.
  TestResult toResult() {
    final wrongByNumber = {for (final m in mistakes) m.questionNumber: m};
    final attempts = <Attempt>[];

    for (var number = 1; number <= 200; number++) {
      final part = partOf(number);
      final mistake = wrongByNumber[number];
      attempts.add(
        Attempt(
          questionNumber: number,
          // A logged mistake records whether it was a wrong answer or a
          // blank, because those are different diagnoses: one is knowledge,
          // the other is pacing.
          chosenIndex: mistake == null ? 0 : (mistake.wasBlank ? null : 1),
          correctIndex: 0,
          part: part,
          // A blank is a pacing problem, so it never counts against a skill.
          skill: (mistake?.wasBlank ?? true) ? null : mistake!.skill,
          timeSpent: mistake?.timeSpent ?? Duration.zero,
        ),
      );
    }

    return TestResult(
      packId: 'logged:$id',
      takenAt: takenAt,
      attempts: attempts,
      duration: duration ?? const Duration(minutes: 120),
      wasExamMode: true,
    );
  }

  /// Which part a question number belongs to, from the fixed TOEIC
  /// layout. This is why a bare list of wrong numbers is enough to be
  /// useful: the part, and therefore the candidate skills, follow from
  /// the number alone.
  static Part partOf(int number) {
    if (number <= 6) return Part.part1;
    if (number <= 31) return Part.part2;
    if (number <= 70) return Part.part3;
    if (number <= 100) return Part.part4;
    if (number <= 130) return Part.part5;
    if (number <= 146) return Part.part6;
    return Part.part7;
  }

  /// Skills that can appear in a given part, for the classification picker.
  ///
  /// Parts 4 and 6 reuse their sibling's skills — a talk tests the same
  /// listening abilities as a conversation — so the picker offers the right
  /// list rather than all 28 tags.
  static List<Skill> skillsFor(Part part) {
    final home = switch (part) {
      Part.part4 => Part.part3,
      Part.part6 => Part.part5,
      _ => part,
    };
    final skills = Skill.values
        .where((s) => s.part == home)
        .toList(growable: true);
    if (part == Part.part6) {
      skills.addAll(Skill.values.where((s) => s.part == Part.part6));
    }
    if (part == Part.part3 || part == Part.part4) {
      // Graphic questions exist in both.
      if (!skills.contains(Skill.listenGraphic)) {
        skills.add(Skill.listenGraphic);
      }
    }
    return skills;
  }

  Map<String, dynamic> toJson() => {
    'id': id,
    'source': sourceName,
    'takenAt': takenAt.toIso8601String(),
    'listeningRaw': listeningRaw,
    'readingRaw': readingRaw,
    'durationSeconds': duration?.inSeconds,
    'note': note,
    'mistakes': mistakes.map((m) => m.toJson()).toList(),
  };

  factory LoggedTest.fromJson(Map<dynamic, dynamic> json) => LoggedTest(
    id: json['id'] as String,
    sourceName: json['source'] as String? ?? '',
    takenAt: DateTime.parse(json['takenAt'] as String),
    listeningRaw: (json['listeningRaw'] as num?)?.toInt(),
    readingRaw: (json['readingRaw'] as num?)?.toInt(),
    duration: json['durationSeconds'] == null
        ? null
        : Duration(seconds: (json['durationSeconds'] as num).toInt()),
    note: json['note'] as String? ?? '',
    mistakes: ((json['mistakes'] as List?) ?? const [])
        .cast<Map<dynamic, dynamic>>()
        .map(LoggedMistake.fromJson)
        .toList(growable: false),
  );
}

/// One question the learner got wrong, and why.
@immutable
class LoggedMistake {
  const LoggedMistake({
    required this.questionNumber,
    this.skill,
    this.wasBlank = false,
    this.timeSpent = Duration.zero,
    this.note = '',
    this.vocabulary = const [],
  });

  final int questionNumber;

  /// The learner's own diagnosis. Null when they skipped it.
  final Skill? skill;

  /// Blank rather than wrong. Separated because a blank at the end of
  /// Reading is a pacing problem and should not be counted as a knowledge
  /// gap in that skill.
  final bool wasBlank;

  final Duration timeSpent;

  /// Free note — "nhầm since/for", "không nghe kịp số". Shown when the
  /// question comes back round.
  final String note;

  /// Words from this question the learner did not know. Mined into the
  /// review deck, so vocabulary comes from actual gaps rather than from a
  /// generic 600-word list.
  final List<String> vocabulary;

  Part get part => LoggedTest.partOf(questionNumber);

  LoggedMistake copyWith({
    Skill? skill,
    bool? wasBlank,
    Duration? timeSpent,
    String? note,
    List<String>? vocabulary,
  }) => LoggedMistake(
    questionNumber: questionNumber,
    skill: skill ?? this.skill,
    wasBlank: wasBlank ?? this.wasBlank,
    timeSpent: timeSpent ?? this.timeSpent,
    note: note ?? this.note,
    vocabulary: vocabulary ?? this.vocabulary,
  );

  Map<String, dynamic> toJson() => {
    'q': questionNumber,
    if (skill != null) 'skill': skill!.name,
    if (wasBlank) 'blank': true,
    if (timeSpent > Duration.zero) 'seconds': timeSpent.inSeconds,
    if (note.isNotEmpty) 'note': note,
    if (vocabulary.isNotEmpty) 'vocab': vocabulary,
  };

  factory LoggedMistake.fromJson(Map<dynamic, dynamic> json) {
    final number = (json['q'] as num).toInt();
    return LoggedMistake(
      questionNumber: number,
      skill: Skill.byName(json['skill'] as String? ?? ''),
      wasBlank: json['blank'] as bool? ?? false,
      timeSpent: Duration(seconds: (json['seconds'] as num?)?.toInt() ?? 0),
      note: json['note'] as String? ?? '',
      vocabulary: ((json['vocab'] as List?) ?? const [])
          .cast<String>()
          .toList(),
    );
  }
}
