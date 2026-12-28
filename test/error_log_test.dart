import 'package:flutter_test/flutter_test.dart';
import 'package:toeic/domain/error_log.dart';
import 'package:toeic/domain/skill.dart';

LoggedTest logOf(List<LoggedMistake> mistakes) => LoggedTest(
  id: 't1',
  sourceName: 'TOEIC4U · Target 900+',
  takenAt: DateTime(2026, 12, 20),
  mistakes: mistakes,
  listeningRaw: 100 - mistakes.where((m) => m.questionNumber <= 100).length,
  readingRaw: 100 - mistakes.where((m) => m.questionNumber > 100).length,
);

void main() {
  group('question number to part', () {
    // The whole feature rests on this: a bare list of wrong numbers is only
    // useful because the TOEIC layout is fixed, so an off-by-one here would
    // quietly file every Part 2 mistake under Part 1.
    test('maps every boundary exactly', () {
      final boundaries = {
        1: Part.part1,
        6: Part.part1,
        7: Part.part2,
        31: Part.part2,
        32: Part.part3,
        70: Part.part3,
        71: Part.part4,
        100: Part.part4,
        101: Part.part5,
        130: Part.part5,
        131: Part.part6,
        146: Part.part6,
        147: Part.part7,
        200: Part.part7,
      };
      boundaries.forEach((number, part) {
        expect(LoggedTest.partOf(number), part, reason: 'câu $number');
      });
    });

    test('the parts add up to a real test', () {
      final counts = <Part, int>{};
      for (var n = 1; n <= 200; n++) {
        final part = LoggedTest.partOf(n);
        counts[part] = (counts[part] ?? 0) + 1;
      }
      for (final part in Part.values) {
        expect(counts[part], part.questionCount, reason: part.label);
      }
    });
  });

  group('skill picker', () {
    test('offers only tags that fit the part', () {
      for (final part in Part.values) {
        final options = LoggedTest.skillsFor(part);
        expect(options, isNotEmpty, reason: part.label);
        // Short enough to show as chips and tap once. A 28-item dropdown
        // would make logging twenty mistakes unbearable.
        expect(options.length, lessThanOrEqualTo(8), reason: part.label);
      }
    });

    test('Part 4 borrows the listening skills, Part 6 the grammar ones', () {
      expect(LoggedTest.skillsFor(Part.part4), contains(Skill.listenGist));
      expect(
        LoggedTest.skillsFor(Part.part6),
        containsAll([Skill.grammarTense, Skill.textCohesion]),
      );
    });

    test('graphic questions are offered in both Part 3 and Part 4', () {
      expect(LoggedTest.skillsFor(Part.part3), contains(Skill.listenGraphic));
      expect(LoggedTest.skillsFor(Part.part4), contains(Skill.listenGraphic));
    });
  });

  group('log becomes a full result', () {
    test('unlogged questions count as correct', () {
      final log = logOf([
        LoggedMistake(questionNumber: 40, skill: Skill.listenInference),
        LoggedMistake(questionNumber: 150, skill: Skill.readInference),
      ]);
      final result = log.toResult();

      expect(result.attempts.length, 200);
      expect(result.correctCount, 198);
      expect(result.listeningRaw, 99);
      expect(result.readingRaw, 99);
    });

    test('a blank is recorded as a blank, not as a wrong answer', () {
      final log = logOf([
        LoggedMistake(
          questionNumber: 198,
          skill: Skill.readInference,
          wasBlank: true,
        ),
        LoggedMistake(questionNumber: 120, skill: Skill.grammarTense),
      ]);
      final result = log.toResult();

      expect(result.blankCount, 1);
      expect(result.mistakes.length, 2);
    });

    test('a realistic 900+ log produces an actionable weakness list', () {
      // Someone at this level misses a handful of specific things, which is
      // exactly the case the ranking has to handle well.
      final log = logOf([
        for (var i = 0; i < 6; i++)
          LoggedMistake(
            questionNumber: 55 + i,
            skill: Skill.listenSpeakerIntent,
          ),
        for (var i = 0; i < 5; i++)
          LoggedMistake(questionNumber: 160 + i, skill: Skill.readInference),
        LoggedMistake(questionNumber: 110, skill: Skill.vocabCollocation),
        LoggedMistake(questionNumber: 115, skill: Skill.vocabCollocation),
        LoggedMistake(questionNumber: 120, skill: Skill.vocabCollocation),
      ]);
      final result = log.toResult();

      // 6 wrong in Listening, 8 in Reading.
      expect(result.totalScore, inInclusiveRange(930, 960));

      final weaknesses = result.weaknesses();
      expect(weaknesses.first.skill, Skill.listenSpeakerIntent);
      expect(weaknesses.first.pointsAvailable, 30);
      // Every weakness carries advice the learner can act on tonight.
      for (final weakness in weaknesses) {
        expect(weakness.skill.hint, isNotEmpty);
      }
    });

    test('trailing blanks in Reading still read as running out of time', () {
      final log = logOf([
        for (var n = 193; n <= 200; n++)
          LoggedMistake(
            questionNumber: n,
            skill: Skill.readScanning,
            wasBlank: true,
          ),
      ]);
      expect(log.toResult().ranOutOfTime, isTrue);
    });
  });

  test('a log round-trips through storage', () {
    final log = logOf([
      LoggedMistake(
        questionNumber: 42,
        skill: Skill.listenParaphrase,
        note: 'nhầm vì đáp án đổi từ',
        vocabulary: ['reimburse', 'itinerary'],
        timeSpent: const Duration(seconds: 18),
      ),
    ]);

    final restored = LoggedTest.fromJson(log.toJson());
    expect(restored.sourceName, log.sourceName);
    expect(restored.mistakes.single.skill, Skill.listenParaphrase);
    expect(restored.mistakes.single.note, 'nhầm vì đáp án đổi từ');
    expect(restored.mistakes.single.vocabulary, ['reimburse', 'itinerary']);
    expect(restored.mistakes.single.timeSpent.inSeconds, 18);
  });

  test('an unclassified or blank mistake is never reported as a weakness', () {
    final result = logOf([
      for (var n = 101; n <= 110; n++) LoggedMistake(questionNumber: n),
      for (var n = 191; n <= 200; n++)
        LoggedMistake(
          questionNumber: n,
          skill: Skill.readInference,
          wasBlank: true,
        ),
    ]).toResult();
    expect(result.mistakes.length, 20);
    expect(result.weaknesses(), isEmpty);
  });

  test('an unknown skill name is dropped rather than guessed', () {
    final restored = LoggedMistake.fromJson({
      'q': 150,
      'skill': 'skillFromAFutureVersion',
    });
    expect(restored.part, Part.part7);
    expect(restored.skill, isNull);
  });
}
