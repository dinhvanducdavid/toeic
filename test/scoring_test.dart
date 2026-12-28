import 'package:flutter_test/flutter_test.dart';
import 'package:toeic/domain/scoring.dart';
import 'package:toeic/domain/skill.dart';

Attempt attempt({
  required int number,
  required bool correct,
  Part part = Part.part5,
  Skill skill = Skill.grammarTense,
  Duration time = const Duration(seconds: 20),
  bool blank = false,
}) {
  return Attempt(
    questionNumber: number,
    chosenIndex: blank ? null : (correct ? 1 : 0),
    correctIndex: 1,
    part: part,
    skill: skill,
    timeSpent: time,
  );
}

TestResult resultOf(List<Attempt> attempts) => TestResult(
  packId: 'p',
  takenAt: DateTime(2026),
  attempts: attempts,
  duration: const Duration(minutes: 120),
  wasExamMode: true,
);

void main() {
  group('score conversion', () {
    // A silently off-by-one table would mis-report every score in the app,
    // which is the one number a learner actually trusts.
    test('both tables cover raw 0 through 100 exactly', () {
      for (var raw = 0; raw <= 100; raw++) {
        expect(ScoreScale.listening(raw), inInclusiveRange(5, 495));
        expect(ScoreScale.reading(raw), inInclusiveRange(5, 495));
      }
    });

    test('more correct answers never score lower', () {
      for (var raw = 1; raw <= 100; raw++) {
        expect(
          ScoreScale.listening(raw),
          greaterThanOrEqualTo(ScoreScale.listening(raw - 1)),
        );
        expect(
          ScoreScale.reading(raw),
          greaterThanOrEqualTo(ScoreScale.reading(raw - 1)),
        );
      }
    });

    test('the ends are anchored where TOEIC puts them', () {
      expect(ScoreScale.listening(0), 5);
      expect(ScoreScale.reading(0), 5);
      expect(ScoreScale.listening(100), 495);
      expect(ScoreScale.reading(100), 495);
    });

    test('published reference points come out as published', () {
      expect(ScoreScale.listening(56), 275);
      expect(ScoreScale.listening(70), 360);
      expect(ScoreScale.listening(89), 470);
      expect(ScoreScale.listening(93), 495);
      expect(ScoreScale.reading(63), 275);
      expect(ScoreScale.reading(83), 390);
      expect(ScoreScale.reading(95), 470);
    });

    test('out-of-range input is clamped rather than throwing', () {
      expect(ScoreScale.listening(-5), 5);
      expect(ScoreScale.reading(200), 495);
    });

    test('a perfect test is 990 and an empty one is 10', () {
      final perfect = resultOf([
        for (var i = 1; i <= 100; i++)
          attempt(number: i, correct: true, part: Part.part3),
        for (var i = 101; i <= 200; i++) attempt(number: i, correct: true),
      ]);
      expect(perfect.totalScore, 990);

      final blank = resultOf([
        for (var i = 1; i <= 100; i++)
          attempt(number: i, correct: false, part: Part.part3, blank: true),
        for (var i = 101; i <= 200; i++)
          attempt(number: i, correct: false, blank: true),
      ]);
      expect(blank.totalScore, 10);
    });

    test('a section score is reported as a band, not false precision', () {
      // band() takes a *section* score, which tops out at 495.
      final (low, high) = ScoreScale.band(400);
      expect(low, 375);
      expect(high, 425);
      // Never outside the legal scale even at the extremes.
      expect(ScoreScale.band(5).$1, 5);
      expect(ScoreScale.band(495).$2, 495);
    });

    test('the total band spans both sections', () {
      final result = resultOf([
        for (var i = 1; i <= 100; i++)
          attempt(number: i, correct: i <= 80, part: Part.part3),
        for (var i = 101; i <= 200; i++) attempt(number: i, correct: i <= 170),
      ]);
      final (low, high) = result.totalBand;
      expect(low, lessThan(result.totalScore));
      expect(high, greaterThan(result.totalScore));
      expect(low, greaterThanOrEqualTo(10));
      expect(high, lessThanOrEqualTo(990));
    });
  });

  group('weakness ranking', () {
    test('ranks by points lost, not by accuracy', () {
      final result = resultOf([
        // 3 of 3 wrong: terrible accuracy, but only 3 questions.
        for (var i = 1; i <= 3; i++)
          attempt(number: i, correct: false, skill: Skill.grammarPronoun),
        // 10 of 30 wrong: better accuracy, far more points on the table.
        for (var i = 4; i <= 13; i++)
          attempt(number: i, correct: false, skill: Skill.vocabCollocation),
        for (var i = 14; i <= 33; i++)
          attempt(number: i, correct: true, skill: Skill.vocabCollocation),
      ]);

      final ranked = result.weaknesses();
      expect(ranked.first.skill, Skill.vocabCollocation);
      expect(ranked.first.pointsAvailable, 50);
    });

    test('ignores samples too small to diagnose', () {
      final result = resultOf([
        attempt(number: 1, correct: false, skill: Skill.grammarPronoun),
        attempt(number: 2, correct: false, skill: Skill.grammarPronoun),
      ]);
      // Two wrong out of two proves nothing; do not tell a learner to spend
      // a week on it.
      expect(result.weaknesses(), isEmpty);
    });

    test('a skill answered perfectly is not a weakness', () {
      final result = resultOf([
        for (var i = 1; i <= 5; i++)
          attempt(number: i, correct: true, skill: Skill.grammarTense),
      ]);
      expect(result.weaknesses(), isEmpty);
    });
  });

  group('pacing', () {
    test('time sinks are slow AND wrong, worst first', () {
      final result = resultOf([
        attempt(number: 1, correct: true, time: const Duration(seconds: 120)),
        attempt(number: 2, correct: false, time: const Duration(seconds: 90)),
        attempt(number: 3, correct: false, time: const Duration(seconds: 140)),
        attempt(number: 4, correct: false, time: const Duration(seconds: 10)),
      ]);

      final sinks = result.timeSinks();
      // Slow but correct is fine; fast and wrong is a knowledge gap, not a
      // pacing one.
      expect(sinks.map((a) => a.questionNumber), [3, 2]);
    });

    test('running out of time is detected from trailing blanks', () {
      final finished = resultOf([
        for (var i = 101; i <= 200; i++) attempt(number: i, correct: true),
      ]);
      expect(finished.ranOutOfTime, isFalse);

      final rushed = resultOf([
        for (var i = 101; i <= 190; i++) attempt(number: i, correct: true),
        for (var i = 191; i <= 200; i++)
          attempt(number: i, correct: false, blank: true),
      ]);
      expect(rushed.ranOutOfTime, isTrue);
    });
  });

  test('blanks are counted separately from wrong answers', () {
    final result = resultOf([
      attempt(number: 1, correct: true),
      attempt(number: 2, correct: false),
      attempt(number: 3, correct: false, blank: true),
    ]);
    expect(result.correctCount, 1);
    expect(result.blankCount, 1);
    expect(result.mistakes.length, 2);
  });
}
