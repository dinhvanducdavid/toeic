import 'scoring.dart';
import 'skill.dart';
import 'test_pack.dart';

/// One sitting of a pack: everything needed to carry on after the app was
/// closed, or to reopen the review after it was handed in.
class ExamSession {
  ExamSession({
    Map<int, int>? answers,
    Set<int>? flagged,
    Set<int>? changed,
    Map<int, Duration>? times,
    this.index = 0,
    this.elapsed = Duration.zero,
  }) : answers = answers ?? {},
       flagged = flagged ?? {},
       changed = changed ?? {},
       times = times ?? {};

  /// Question number -> chosen option.
  final Map<int, int> answers;
  final Set<int> flagged;
  final Set<int> changed;
  final Map<int, Duration> times;

  /// The question on screen, as a position in the pack.
  int index;

  /// Time worked. Does not advance while the exam is closed.
  Duration elapsed;

  /// Time that counts against the Reading allowance. In a full test the
  /// Listening section before it does not.
  Duration readingTime(TestPack pack) => !pack.hasListening
      ? elapsed
      : pack
            .inSection(Section.reading)
            .fold(
              Duration.zero,
              (sum, q) => sum + (times[q.number] ?? Duration.zero),
            );

  /// Null for packs without a time limit.
  Duration? remainingIn(TestPack pack) {
    final allowance = pack.allowance;
    if (allowance == null) return null;
    final left = allowance - readingTime(pack);
    return left.isNegative ? Duration.zero : left;
  }

  TestResult toResult(TestPack pack) => TestResult.from(
    pack: pack,
    answers: answers,
    times: times,
    changed: changed,
    duration: elapsed,
    wasExamMode: true,
  );

  Map<String, dynamic> toJson() => {
    'answers': {for (final e in answers.entries) '${e.key}': e.value},
    'times': {
      for (final e in times.entries) '${e.key}': e.value.inMilliseconds,
    },
    'flagged': flagged.toList(),
    'changed': changed.toList(),
    'index': index,
    'elapsed': elapsed.inMilliseconds,
  };

  factory ExamSession.fromJson(Map<String, dynamic> json) => ExamSession(
    answers: {
      for (final e in (json['answers'] as Map).entries)
        int.parse(e.key as String): e.value as int,
    },
    times: {
      for (final e in (json['times'] as Map).entries)
        int.parse(e.key as String): Duration(milliseconds: e.value as int),
    },
    flagged: {...(json['flagged'] as List).cast<int>()},
    changed: {...(json['changed'] as List).cast<int>()},
    index: json['index'] as int,
    elapsed: Duration(milliseconds: json['elapsed'] as int),
  );
}
