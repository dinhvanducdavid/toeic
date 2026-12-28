import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:toeic/data/app_store.dart';
import 'package:toeic/data/speech.dart';
import 'package:toeic/domain/error_log.dart';
import 'package:toeic/domain/exam_session.dart';
import 'package:toeic/domain/skill.dart';
import 'package:toeic/domain/test_pack.dart';
import 'package:toeic/main.dart';
import 'package:toeic/ui/screens/import_screen.dart';

import 'fake_speech.dart';

final bundledCount = AppStore.bundled.expand((packs) => packs).length;

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  setUp(() => SharedPreferences.setMockInitialValues({}));

  Future<AppStore> open(WidgetTester tester, {Speech? speech}) async {
    tester.view.physicalSize = const Size(1080, 2340);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    final store = (await tester.runAsync(AppStore.load))!;
    await tester.pumpWidget(
      ToeicApp(store: store, speech: speech ?? FakeSpeech(const [])),
    );
    await tester.pump(const Duration(seconds: 1));
    return store;
  }

  test('bundled packs are valid drills with explanations', () async {
    final store = await AppStore.load();
    for (final pack in store.packs) {
      expect(pack.validate(fullTest: false), isEmpty, reason: pack.id);
    }
    final ids = [
      for (final pack in [...store.exams, ...store.packs]) pack.id,
    ];
    expect(ids.toSet(), hasLength(ids.length));
    for (final mock in store.tests) {
      expect(mock.full.validate(), isEmpty, reason: mock.full.id);
    }
  });

  testWidgets('a passage keeps its place between questions on the same text', (
    tester,
  ) async {
    final store = await open(tester);
    final pack = store.packs.firstWhere((p) => p.id == 'part7-multi-01');
    await tester.scrollUntilVisible(find.text(pack.title), 200);
    await tester.ensureVisible(find.text(pack.title));
    await tester.pumpAndSettle();
    await tester.tap(find.text(pack.title));
    await tester.pumpAndSettle();

    double offset() => tester
        .widget<SingleChildScrollView>(find.byType(SingleChildScrollView).first)
        .controller!
        .offset;
    await tester.drag(
      find.byType(SingleChildScrollView).first,
      const Offset(0, -300),
    );
    await tester.pumpAndSettle();
    final reached = offset();
    expect(reached, greaterThan(100));

    await tester.tap(find.text('Tiếp'));
    await tester.pumpAndSettle();
    expect(find.text('Câu 177'), findsOneWidget);
    expect(find.byTooltip('Hiện thanh đáp án'), findsOneWidget);
    expect(offset(), reached);

    await tester.drag(
      find.bySemanticsLabel('Kéo để đổi cỡ khung đọc'),
      const Offset(0, -2000),
    );
    await tester.pumpAndSettle();
    expect(tester.takeException(), isNull);
  });

  test('the template offered to learners imports as is', () {
    expect(parsePack(packTemplate).problems, isEmpty);
  });

  test('bad packs are refused with reasons, never a crash', () {
    expect(parsePack('not json').problems, isNotEmpty);
    expect(parsePack('[]').problems, isNotEmpty);
    expect(parsePack('{}').problems, isNotEmpty);
    final noQuestions = jsonDecode(packTemplate) as Map<String, dynamic>
      ..['questions'] = [];
    expect(parsePack(jsonEncode(noQuestions)).problems, isNotEmpty);
    final badKey = jsonDecode(packTemplate) as Map<String, dynamic>;
    ((badKey['questions'] as List).first as Map)['correct'] = 9;
    expect(parsePack(jsonEncode(badKey)).problems, isNotEmpty);
  });

  test('logs, imported packs and scores survive a restart', () async {
    final store = await AppStore.load();
    expect(await store.importPack(packTemplate), isNull);
    final pack = store.packs.last;
    ExamSession sitting(int right) => ExamSession(
      answers: {
        for (final q in pack.questions.take(right)) q.number: q.correctIndex,
      },
    );
    await store.finish(pack, sitting(2));
    await store.finish(pack, sitting(1));
    await store.addLog(
      LoggedTest(
        id: '1',
        sourceName: 'Đề 1',
        takenAt: DateTime(2026, 12, 28),
        listeningRaw: 100,
        readingRaw: 99,
        mistakes: const [LoggedMistake(questionNumber: 101)],
      ),
    );

    final again = await AppStore.load();
    expect(again.packs, hasLength(bundledCount + 1));
    expect(again.scoreFor(again.packs.last), (last: 1, best: 2, total: 2));
    expect(again.logs.single.mistakes.single.skill, isNull);
  });

  testWidgets('a drill runs from home to review and is scored', (tester) async {
    final store = await open(tester);
    final pack = store.packs.first;
    await tester.scrollUntilVisible(find.text(pack.title), 200);
    await tester.ensureVisible(find.text(pack.title));
    await tester.pumpAndSettle();
    await tester.tap(find.text(pack.title));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));

    // First question right, the rest left blank. Each page turn needs one
    // frame to start and one to finish.
    final first = pack.questions.first;
    await tester.tap(find.text(first.choices[first.correctIndex]));
    await tester.pump(const Duration(milliseconds: 300));
    for (var i = 0; i < pack.questions.length + 1; i++) {
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 500));
      final next = find.text('Tiếp');
      if (next.evaluate().isEmpty) break;
      await tester.tap(next);
    }
    await tester.pump(const Duration(seconds: 1));
    await tester.tap(find.text('Nộp bài'));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    expect(find.textContaining('Còn 29 câu'), findsOneWidget);
    await tester.tap(find.text('Nộp'));
    await tester.pumpAndSettle();

    expect(find.text('1/30 câu đúng'), findsOneWidget);
    expect(store.scoreFor(pack)?.last, 1);
    expect(tester.takeException(), isNull);
  });

  Future<void> tapPack(WidgetTester tester, TestPack pack) async {
    await tester.scrollUntilVisible(find.text(pack.title), 200);
    await tester.ensureVisible(find.text(pack.title));
    await tester.pumpAndSettle();
    await tester.tap(find.text(pack.title));
    await tester.pumpAndSettle();
  }

  testWidgets('a drill left halfway resumes after a restart', (tester) async {
    final store = await open(tester);
    final pack = store.packs.first;
    await tapPack(tester, pack);
    await tester.tap(find.text(pack.questions.first.choices.first));
    await tester.pump(const Duration(milliseconds: 300));
    await tester.pumpAndSettle();
    expect(find.text('Câu 102'), findsOneWidget);

    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    await tester.tap(find.text('Thoát'));
    await tester.pumpAndSettle();
    expect(find.text('Tiếp'), findsNothing);
    expect(store.scoreFor(pack), isNull);

    await tester.pumpWidget(const SizedBox());
    final again = await open(tester);
    expect(again.draftFor(pack)?.answers, {101: 0});
    await tapPack(tester, pack);
    await tester.tap(find.text('Làm tiếp'));
    await tester.pumpAndSettle();
    expect(find.text('Câu 102'), findsOneWidget);
    expect(find.text('Đã làm 1/30'), findsOneWidget);
  });

  testWidgets('the clock stops and work is saved when the app is hidden', (
    tester,
  ) async {
    final store = await open(tester);
    await tapPack(tester, store.tests.first.reading);
    expect(store.draftFor(store.tests.first.reading), isNull);
    for (final state in [
      AppLifecycleState.inactive,
      AppLifecycleState.hidden,
      AppLifecycleState.paused,
    ]) {
      tester.binding.handleAppLifecycleStateChanged(state);
    }
    expect(store.draftFor(store.tests.first.reading), isNotNull);
    for (final state in [
      AppLifecycleState.hidden,
      AppLifecycleState.inactive,
      AppLifecycleState.resumed,
    ]) {
      tester.binding.handleAppLifecycleStateChanged(state);
    }
  });

  testWidgets('the Reading exam hands itself in at 75 minutes and can be '
      'reviewed later', (tester) async {
    final store = await open(tester);
    final exam = store.tests.first.reading;
    expect(exam.isFull(Section.reading), isTrue);
    expect(exam.allowance, const Duration(minutes: 75));
    await store.saveDraft(
      exam,
      ExamSession(
        answers: {
          for (final q in exam.questions.take(83)) q.number: q.correctIndex,
        },
        index: 82,
        elapsed: const Duration(minutes: 74, seconds: 59, milliseconds: 999),
      ),
    );
    await tester.pumpAndSettle();
    await tapPack(tester, exam);
    await tester.tap(find.text('Làm tiếp'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 5)),
    );
    await tester.pump(const Duration(seconds: 1));
    await tester.pumpAndSettle();

    expect(find.text('83/100 câu đúng'), findsOneWidget);
    // 83 correct is a published reference point: 390, shown as a range.
    expect(find.text('Điểm Reading ước tính 365–415'), findsOneWidget);
    expect(store.draftFor(exam), isNull);

    await tester.pageBack();
    await tester.pumpAndSettle();
    await tapPack(tester, exam);
    await tester.tap(find.text('Xem lại bài đã nộp gần nhất'));
    await tester.pumpAndSettle();
    expect(find.text('83/100 câu đúng'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('the answer pad answers, moves, turns and hides, and remembers', (
    tester,
  ) async {
    final store = await open(tester);
    final pack = store.packs.first;
    await tapPack(tester, pack);
    final a = find.byKey(const ValueKey('pad-A'));
    final d = find.byKey(const ValueKey('pad-D'));

    // Three quick taps: the ones landing mid-turn must not count.
    await tester.tap(d);
    await tester.pump(const Duration(milliseconds: 200));
    await tester.pump(const Duration(milliseconds: 100));
    await tester.tap(d);
    await tester.pumpAndSettle();
    expect(find.text('Câu 102'), findsOneWidget);
    expect(store.draftFor(pack)?.answers, {101: 3});

    final before = tester.getCenter(a);
    await tester.drag(a, const Offset(-60, -200));
    await tester.pumpAndSettle();
    expect(tester.getCenter(a).dy, lessThan(before.dy - 100));
    expect(find.text('Câu 102'), findsOneWidget);
    expect(store.draftFor(pack)?.answers, {101: 3});

    await tester.tap(find.bySemanticsLabel('Xoay thanh đáp án'));
    await tester.pumpAndSettle();
    expect(tester.getCenter(a).dx, tester.getCenter(d).dx);

    // Pushed far off screen, it stops at the edge.
    await tester.drag(a, const Offset(900, 3000));
    await tester.pumpAndSettle();
    expect(store.padLayout(passage: false).x, 1);
    expect(store.padLayout(passage: false).y, 1);
    expect(tester.getRect(d).right, lessThanOrEqualTo(360));

    await tester.tap(find.byTooltip('Ẩn thanh đáp án'));
    await tester.pumpAndSettle();
    expect(a, findsNothing);
    // Passages keep their own setting.
    expect(store.padLayout(passage: true).x, 1);
    expect(store.padLayout(passage: true).vertical, isFalse);
    final again = (await tester.runAsync(AppStore.load))!;
    expect(again.padLayout(passage: false), (
      x: 1.0,
      y: 1.0,
      vertical: true,
      visible: false,
    ));
    expect(tester.takeException(), isNull);
  });

  const voices = [
    DeviceVoice(name: 'en-us-x-iob-local', locale: 'en-US'),
    DeviceVoice(name: 'en-us-x-iol-local', locale: 'en-US'),
  ];

  /// Lets the engine finish its line and the pause after it.
  Future<void> endLine(WidgetTester tester, FakeSpeech speech) async {
    speech.finishLine();
    await tester.pump(const Duration(seconds: 1));
  }

  testWidgets('Part 2 plays by itself and an early answer waits for the end', (
    tester,
  ) async {
    final speech = FakeSpeech(voices);
    final store = await open(tester, speech: speech);
    final pack = store.packs.firstWhere((p) => p.id == 'part2-advanced-01');
    await tapPack(tester, pack);
    await tester.pump();
    expect(speech.awake, isTrue);
    expect(speech.said.single.$2, pack.promptOf(pack.questions.first));
    // Nothing of what is said may be on screen, and only three options.
    expect(find.text(speech.said.single.$2), findsNothing);
    expect(find.byKey(const ValueKey('pad-C')), findsOneWidget);
    expect(find.byKey(const ValueKey('pad-D')), findsNothing);

    await tester.tap(find.byKey(const ValueKey('pad-B')));
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('Câu 7'), findsOneWidget);
    for (var i = 0; i < 4; i++) {
      await endLine(tester, speech);
    }
    expect(speech.said[1].$2, startsWith('A. '));
    expect(speech.said[3].$2, startsWith('C. '));
    // The two people sound different.
    expect(speech.said[0].$1, isNot(speech.said[1].$1));
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('Câu 8'), findsOneWidget);
    expect(store.draftFor(pack)?.answers, {7: 1});

    // Leaving silences it.
    await tester.binding.handlePopRoute();
    await tester.pump(const Duration(seconds: 1));
    await tester.tap(find.text('Thoát'));
    await tester.pump(const Duration(seconds: 1));
    await tester.pump(const Duration(seconds: 1));
    final said = speech.said.length;
    await tester.pump(const Duration(seconds: 5));
    expect(speech.said, hasLength(said));
    expect(speech.awake, isFalse);
  });

  testWidgets('Part 3 shows its three questions together and waits to play', (
    tester,
  ) async {
    final speech = FakeSpeech(voices);
    final store = await open(tester, speech: speech);
    final pack = store.packs.firstWhere((p) => p.id == 'part3-advanced-01');
    await tapPack(tester, pack);
    expect(speech.said, isEmpty);
    for (final q in pack.questions.take(3)) {
      expect(find.text('${q.number}. ${q.prompt}'), findsOneWidget);
    }

    await tester.tap(find.text('Đọc trước câu hỏi rồi bấm để nghe'));
    await tester.pump();
    expect(speech.said, hasLength(1));

    // The pad works through the three questions in turn.
    for (final (i, letter) in ['A', 'B', 'C'].indexed) {
      expect(find.text('Câu ${32 + i}'), findsOneWidget);
      await tester.tap(find.byKey(ValueKey('pad-$letter')));
      await tester.pump();
      await tester.pump(const Duration(seconds: 1));
    }
    expect(store.draftFor(pack)?.answers, {32: 0, 33: 1, 34: 2});
    expect(find.text('Câu 34'), findsOneWidget);
    expect(speech.awake, isTrue);

    await tester.tap(find.text('Tiếp'));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('Câu 35'), findsOneWidget);
    expect(speech.awake, isFalse);

    // The answer sheet can reach a question in the middle of a page.
    await tester.tap(find.byTooltip('Phiếu trả lời'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('39').last);
    await tester.pumpAndSettle();
    expect(find.text('Câu 39'), findsOneWidget);
    final jumped = pack.questions.firstWhere((q) => q.number == 39);
    expect(
      tester.getTopLeft(find.text('39. ${jumped.prompt}')).dy,
      lessThan(tester.getTopLeft(find.byKey(const ValueKey('pad-A'))).dy),
    );
    expect(tester.takeException(), isNull);
  });

  testWidgets('Part 1 shows its photograph and prints none of the statements', (
    tester,
  ) async {
    final speech = FakeSpeech(voices);
    final store = await open(tester, speech: speech);
    final pack = store.packs.firstWhere((p) => p.id == 'part1-advanced-01');
    await tapPack(tester, pack);
    await tester.pump();
    expect(find.bySemanticsLabel('Ảnh của câu hỏi'), findsOneWidget);
    expect(speech.said.single.$2, 'Number 1. Look at the picture.');
    expect(find.byKey(const ValueKey('pad-D')), findsOneWidget);
    await tester.pump(const Duration(seconds: 2));
    for (var i = 0; i < 5; i++) {
      speech.finishLine();
      await tester.pump(const Duration(seconds: 2));
    }
    expect(speech.said, hasLength(5));
    for (final choice in pack.choicesOf(pack.questions.first)) {
      expect(find.textContaining(choice), findsNothing);
    }
    // In practice nothing moves on by itself, and it can be heard again.
    await tester.pump(const Duration(seconds: 20));
    expect(find.text('Câu 1'), findsOneWidget);
    expect(find.text('Nghe lại'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  /// Speaks everything on the page: [lines] of script after the lead.
  Future<void> hearOut(
    WidgetTester tester,
    FakeSpeech speech,
    int lines,
  ) async {
    speech.finishLine();
    await tester.pump(const Duration(milliseconds: 1300));
    for (var i = 0; i < lines; i++) {
      speech.finishLine();
      await tester.pump(const Duration(milliseconds: 1000));
    }
  }

  testWidgets('the Listening exam plays once and moves on by itself', (
    tester,
  ) async {
    final speech = FakeSpeech(voices);
    final store = await open(tester, speech: speech);
    await tapPack(tester, store.tests.first.listening);
    await tester.pump();
    expect(speech.said, hasLength(1));

    // Neither the button, a swipe nor the answer sheet gets past a
    // recording, and an answer does not turn the page.
    await tester.tap(find.byKey(const ValueKey('pad-A')));
    await tester.tap(find.text('Tiếp'));
    await tester.drag(find.byType(PageView), const Offset(-600, 0));
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Câu 1'), findsOneWidget);
    await tester.tap(find.byTooltip('Phiếu trả lời'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    await tester.tap(find.text('4'));
    await tester.pump();
    expect(find.text('Phiếu trả lời'), findsOneWidget);
    await tester.binding.handlePopRoute();
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Câu 1'), findsOneWidget);

    // Five seconds to answer, then the next one starts.
    await hearOut(tester, speech, 4);
    expect(find.textContaining('Trả lời · còn'), findsOneWidget);
    expect(speech.awake, isTrue);
    for (var i = 0; i < 6; i++) {
      await tester.pump(const Duration(seconds: 1));
    }
    expect(find.text('Câu 2'), findsOneWidget);
    expect(speech.said.last.$2, startsWith('Number 2.'));

    // Turning early leaves the rest of the time for reading ahead.
    await hearOut(tester, speech, 4);
    final said = speech.said.length;
    await tester.tap(find.text('Tiếp'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Câu 3'), findsOneWidget);
    expect(find.textContaining('phát sau'), findsOneWidget);
    expect(speech.said, hasLength(said));
    for (var i = 0; i < 6; i++) {
      await tester.pump(const Duration(seconds: 1));
    }
    expect(speech.said.last.$2, startsWith('Number 3.'));

    // Hiding the app cuts it off; coming back plays it from the top.
    for (final state in [
      AppLifecycleState.inactive,
      AppLifecycleState.hidden,
      AppLifecycleState.inactive,
      AppLifecycleState.resumed,
    ]) {
      tester.binding.handleAppLifecycleStateChanged(state);
    }
    await tester.pump(const Duration(milliseconds: 100));
    expect(speech.said, hasLength(said + 2));
    expect(speech.said.last.$2, startsWith('Number 3.'));
    expect(tester.takeException(), isNull);
  });

  testWidgets('the full test starts the 75 minutes at Reading, for good', (
    tester,
  ) async {
    final speech = FakeSpeech(voices);
    final store = await open(tester, speech: speech);
    final exam = store.tests.first.full;
    expect(
      exam.stimuli,
      hasLength(
        store.tests.first.packs.fold<int>(
          0,
          (sum, p) => sum + p.stimuli.length,
        ),
      ),
    );
    final last = exam.questions.indexWhere((q) => q.number == 100);
    await store.saveDraft(
      exam,
      ExamSession(
        answers: {98: 0, 99: 0},
        times: {50: const Duration(minutes: 44)},
        index: last,
        elapsed: const Duration(minutes: 44),
      ),
    );
    await tester.pumpAndSettle();
    expect(find.textContaining('Reading còn 75 phút'), findsOneWidget);
    await tapPack(tester, exam);
    await tester.tap(find.text('Làm tiếp'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(
      speech.said.single.$2,
      'Questions 98 through 100 refer to the following talk and chart.',
    );
    await hearOut(
      tester,
      speech,
      exam.stimulusFor(exam.questions[last])!.script.length,
    );
    await tester.tap(find.text('Tiếp'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 500));
    expect(find.text('Câu 101'), findsOneWidget);
    expect(find.textContaining(RegExp(r'^7[45]:\d\d$')), findsOneWidget);
    expect(speech.awake, isFalse);

    // No way back into Listening.
    await tester.tap(find.byIcon(Icons.arrow_back_rounded));
    await tester.drag(find.byType(PageView), const Offset(600, 0));
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('Câu 101'), findsOneWidget);
    await tester.tap(find.text('Tiếp'));
    await tester.pump();
    await tester.pump(const Duration(seconds: 1));
    await tester.drag(find.byType(PageView), const Offset(600, 0));
    await tester.pump(const Duration(seconds: 1));
    await tester.pump(const Duration(seconds: 1));
    expect(find.text('Câu 101'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  testWidgets('the second test is chosen on home, kept apart and remembered', (
    tester,
  ) async {
    final store = await open(tester);
    final [one, two, ...] = store.tests;
    expect(find.text(one.full.title), findsOneWidget);
    await tester.scrollUntilVisible(find.text('Đề 2'), 200);
    await tester.tap(find.text('Đề 2'));
    await tester.pumpAndSettle();
    expect(find.text(one.full.title), findsNothing);
    await tapPack(tester, two.packs.first);
    expect(
      find.textContaining('The museum has', findRichText: true),
      findsOneWidget,
    );
    await tester.binding.handlePopRoute();
    await tester.pumpAndSettle();
    await tester.tap(find.text('Thoát'));
    await tester.pumpAndSettle();
    for (final pack in two.packs) {
      await tester.scrollUntilVisible(find.text(pack.title), 200);
    }
    expect(store.draftFor(one.packs.first), isNull);

    final again = (await tester.runAsync(AppStore.load))!;
    expect(again.currentTest.number, 2);
    expect(tester.takeException(), isNull);
  });

  testWidgets('a finished full test shows both sections and their sum', (
    tester,
  ) async {
    final store = await open(tester);
    final exam = store.tests.first.full;
    await store.finish(
      exam,
      ExamSession(
        answers: {
          for (final q in exam.questions)
            if (q.number <= 183) q.number: q.correctIndex,
        },
        elapsed: const Duration(minutes: 115),
      ),
    );
    await tester.pumpAndSettle();
    await tapPack(tester, exam);
    await tester.tap(find.text('Xem lại bài đã nộp gần nhất'));
    await tester.pumpAndSettle();
    expect(find.text('183/200 câu đúng'), findsOneWidget);
    expect(find.text('Part 1: 6/6'), findsOneWidget);
    expect(find.text('Điểm Reading ước tính 365–415'), findsOneWidget);
    expect(find.text('Điểm Listening ước tính 470–495'), findsOneWidget);
    expect(find.text('Điểm tổng ước tính 835–910'), findsOneWidget);
    expect(tester.takeException(), isNull);
  });

  test('a full test is scored by section, Reading time apart', () {
    final session = ExamSession(
      times: {
        100: const Duration(minutes: 45),
        101: const Duration(minutes: 5),
      },
      elapsed: const Duration(minutes: 50),
    );
    Question question(int number, Part part) => Question(
      number: number,
      part: part,
      skill: Skill.listenGist,
      prompt: 'x',
      choices: const ['a', 'b', 'c', 'd'],
      correctIndex: 0,
      explanation: 'x',
    );
    final pack = TestPack(
      id: 'x',
      title: 'x',
      paced: true,
      questions: [question(100, Part.part4), question(101, Part.part5)],
      stimuli: const {},
    );
    expect(session.readingTime(pack), const Duration(minutes: 5));
  });

  testWidgets('without a suitable voice it says so instead of guessing', (
    tester,
  ) async {
    final store = await open(tester, speech: FakeSpeech([voices.first]));
    await tapPack(
      tester,
      store.packs.firstWhere((p) => p.id == 'part2-advanced-01'),
    );
    expect(find.textContaining('thiếu giọng đọc phù hợp'), findsOneWidget);
  });

  testWidgets('a finished listening set can be read and replayed', (
    tester,
  ) async {
    final speech = FakeSpeech(voices);
    final store = await open(tester, speech: speech);
    final pack = store.packs.firstWhere((p) => p.id == 'part2-advanced-01');
    await store.finish(pack, ExamSession(answers: {7: 0}));
    await tester.pumpAndSettle();
    await tester.scrollUntilVisible(
      find.text('30 câu · 10 phút · chưa làm'),
      200,
    );
    await tapPack(tester, pack);
    await tester.tap(find.text('Xem lại bài đã nộp gần nhất'));
    await tester.pumpAndSettle();
    final first = pack.questions.first;
    await tester.scrollUntilVisible(
      find.text(pack.promptOf(first)),
      200,
      scrollable: find.byType(Scrollable).first,
    );
    expect(find.textContaining(pack.choicesOf(first).first), findsOneWidget);
    await tester.tap(find.text('Bấm để nghe').first);
    await tester.pump();
    expect(speech.said, hasLength(1));
    expect(tester.takeException(), isNull);
  });

  test('replacing an imported pack drops sittings of the old one', () async {
    final store = await AppStore.load();
    await store.importPack(packTemplate);
    final pack = store.packs.last;
    await store.saveDraft(pack, ExamSession(answers: {101: 0}));
    await store.finish(pack, ExamSession(answers: {101: 0}));
    await store.importPack(packTemplate);
    final again = await AppStore.load();
    expect(again.draftFor(pack), isNull);
    expect(again.lastSessionFor(pack), isNull);
    expect(again.scoreFor(pack), isNull);
  });

  testWidgets('the error log opens from home', (tester) async {
    await open(tester);
    await tester.tap(find.text('Ghi lại bài vừa thi'));
    await tester.pumpAndSettle();
    expect(find.byType(TextField), findsWidgets);
    expect(tester.takeException(), isNull);
  });

  testWidgets('the import screen loads the template into the app', (
    tester,
  ) async {
    final store = await open(tester);
    await tester.scrollUntilVisible(find.text('Nhập bộ đề'), 200);
    await tester.tap(find.text('Nhập bộ đề'));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Điền mẫu'));
    await tester.pumpAndSettle();
    await tester.scrollUntilVisible(
      find.text('Nhập'),
      200,
      scrollable: find.byType(Scrollable).first,
    );
    await tester.tap(find.text('Nhập'));
    await tester.pumpAndSettle();
    expect(store.packs, hasLength(bundledCount + 1));
    await tester.scrollUntilVisible(find.text('Bộ đề của tôi'), 200);
  });
}
