import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../domain/error_log.dart';
import '../domain/exam_session.dart';
import '../domain/skill.dart';
import '../domain/test_pack.dart';

/// Best and latest score on one pack.
typedef PackScore = ({int last, int best, int total});

/// Where the floating answer buttons sit. [x] and [y] are shares of the free
/// space, so a spot survives a different screen size or number of options.
typedef PadLayout = ({double x, double y, bool vertical, bool visible});

/// Reads a pack the learner supplies.
///
/// Returns either a pack or the reasons it was refused, in words the person
/// who made the file can act on. Never throws on bad input.
({TestPack? pack, List<String> problems}) parsePack(String raw) {
  final TestPack pack;
  try {
    pack = TestPack.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  } on FormatException catch (e) {
    return (pack: null, problems: ['Không đọc được: ${e.message}']);
  } on Object {
    // A missing or wrongly typed field surfaces as a TypeError.
    return (
      pack: null,
      problems: ['Thiếu trường hoặc sai kiểu dữ liệu. So lại với mẫu.'],
    );
  }
  final problems = [
    if (pack.questions.isEmpty) 'Bộ đề không có câu nào',
    for (final q in pack.questions)
      if (q.part == Part.part1)
        'Câu ${q.number}: Part 1 cần ảnh nên chưa nhập được',
    for (final q in pack.questions)
      if (!q.isPrinted && q.part.number > 2) 'Câu ${q.number}: thiếu lựa chọn',
    ...pack.validate(fullTest: false, needExplanations: false),
  ];
  return (pack: problems.isEmpty ? pack : null, problems: problems);
}

/// One bundled test: its drills, and the same questions put together the way
/// they are sat on the day.
class MockTest {
  MockTest(this.number, this.packs);

  final int number;
  final List<TestPack> packs;

  late final reading = _exam(
    'reading-exam',
    'Thi Reading',
    packs.where((pack) => !pack.hasListening),
  );
  late final listening = _exam(
    'listening-exam',
    'Thi Listening',
    packs.where((pack) => pack.hasListening),
  );
  late final full = _exam('full-exam', 'Thi full', packs);
  late final exams = [full, listening, reading];

  TestPack _exam(String id, String title, Iterable<TestPack> packs) => TestPack(
    id: '$id-${'$number'.padLeft(2, '0')}',
    title: '$title · Đề $number',
    paced: true,
    questions: [for (final pack in packs) ...pack.questions]
      ..sort((a, b) => a.number.compareTo(b.number)),
    stimuli: {for (final pack in packs) ...pack.stimuli},
  );
}

/// Everything the app keeps, all of it on this device.
class AppStore extends ChangeNotifier {
  AppStore._(this._prefs);

  static const _kLogs = 'logs';
  static const _kPacks = 'packs';
  static const _kScores = 'scores';
  static const _kDraft = 'draft.';
  static const _kDone = 'done.';
  static const _kPad = 'pad';
  static const _kTest = 'test';

  /// The packs that make up each bundled test, in the order they are listed.
  static const bundled = [
    [
      'part5_advanced_01',
      'part6_advanced_01',
      'part7_single_01',
      'part7_multi_01',
      'part1_advanced_01',
      'part2_advanced_01',
      'part3_advanced_01',
      'part4_advanced_01',
    ],
    [
      'part5_advanced_02',
      'part6_advanced_02',
      'part7_single_02',
      'part7_multi_02',
      'part1_advanced_02',
      'part2_advanced_02',
      'part3_advanced_02',
      'part4_advanced_02',
    ],
  ];

  final SharedPreferences _prefs;
  final List<LoggedTest> _logs = [];
  final List<MockTest> tests = [];
  final Map<String, (TestPack, String)> _imported = {};
  final Map<String, PackScore> _scores = {};

  /// Unfinished sittings and the last one handed in, by pack id.
  final Map<String, ExamSession> _drafts = {};
  final Map<String, ExamSession> _done = {};

  static Future<AppStore> load({AssetBundle? bundle}) async {
    final store = AppStore._(await SharedPreferences.getInstance());
    for (final (i, names) in bundled.indexed) {
      final packs = <TestPack>[];
      for (final name in names) {
        final raw = await (bundle ?? rootBundle).loadString(
          'assets/packs/$name.json',
        );
        packs.add(TestPack.fromJson(jsonDecode(raw) as Map<String, dynamic>));
      }
      store.tests.add(MockTest(i + 1, packs));
    }
    for (final raw in store._prefs.getStringList(_kLogs) ?? const []) {
      try {
        store._logs.add(LoggedTest.fromJson(jsonDecode(raw) as Map));
      } on Object {
        continue; // One damaged record must not lose the others.
      }
    }
    for (final raw in store._prefs.getStringList(_kPacks) ?? const []) {
      final pack = parsePack(raw).pack;
      if (pack != null) store._imported[pack.id] = (pack, raw);
    }
    for (final pack in [...store.exams, ...store.packs]) {
      store._drafts.addAll(store._readSession(_kDraft, pack));
      store._done.addAll(store._readSession(_kDone, pack));
    }
    final scores = store._prefs.getString(_kScores);
    if (scores != null) {
      (jsonDecode(scores) as Map).forEach((id, v) {
        final n = (v as List).cast<int>();
        store._scores[id as String] = (last: n[0], best: n[1], total: n[2]);
      });
    }
    return store;
  }

  Map<String, ExamSession> _readSession(String prefix, TestPack pack) {
    final raw = _prefs.getString('$prefix${pack.id}');
    if (raw == null) return const {};
    try {
      final json = jsonDecode(raw) as Map<String, dynamic>;
      return {pack.id: ExamSession.fromJson(json)};
    } on Object {
      return const {}; // Unreadable: the pack simply starts afresh.
    }
  }

  /// Remembered separately for questions with a [passage]: a spot that is
  /// empty in Part 5 sits on top of the text in Part 7. There the options are
  /// already within reach of a thumb, so the buttons start out hidden.
  /// Otherwise they start low and to the right.
  PadLayout padLayout({required bool passage}) {
    final saved = _prefs.getStringList('$_kPad.$passage');
    if (saved == null || saved.length != 4) {
      return (x: 1, y: 1, vertical: false, visible: !passage);
    }
    return (
      x: (double.tryParse(saved[0]) ?? 1).clamp(0, 1),
      y: (double.tryParse(saved[1]) ?? 1).clamp(0, 1),
      vertical: saved[2] == 'true',
      visible: saved[3] == 'true',
    );
  }

  Future<void> savePadLayout(PadLayout pad, {required bool passage}) =>
      _prefs.setStringList('$_kPad.$passage', [
        '${pad.x}',
        '${pad.y}',
        '${pad.vertical}',
        '${pad.visible}',
      ]);

  static String _voiceKey(VoiceSpec spec) =>
      'voice.${spec.locale}.${spec.female ? 'f' : 'm'}';

  /// The device voice the learner chose for this accent and gender.
  String? voiceFor(VoiceSpec spec) => _prefs.getString(_voiceKey(spec));

  /// A voice is one gender only, so choosing it for one clears the other.
  Future<void> chooseVoice(VoiceSpec spec, String? name) async {
    final other = VoiceSpec(locale: spec.locale, female: !spec.female);
    final saves = [
      if (name == null)
        _prefs.remove(_voiceKey(spec))
      else
        _prefs.setString(_voiceKey(spec), name),
      if (name != null && voiceFor(other) == name)
        _prefs.remove(_voiceKey(other)),
    ];
    notifyListeners();
    await Future.wait(saves);
  }

  ExamSession? draftFor(TestPack pack) => _drafts[pack.id];
  ExamSession? lastSessionFor(TestPack pack) => _done[pack.id];

  Future<void> saveDraft(TestPack pack, ExamSession session) async {
    _drafts[pack.id] = session;
    notifyListeners();
    await _prefs.setString('$_kDraft${pack.id}', jsonEncode(session.toJson()));
  }

  /// Hands a sitting in. The finished copy is written before the draft goes,
  /// so being killed in between loses nothing.
  Future<void> finish(TestPack pack, ExamSession session) async {
    _done[pack.id] = session;
    _drafts.remove(pack.id);
    await _prefs.setString('$_kDone${pack.id}', jsonEncode(session.toJson()));
    await _prefs.remove('$_kDraft${pack.id}');
    await _recordScore(pack, session.toResult(pack).correctCount);
  }

  /// Sittings refer to questions by number, so they are meaningless once the
  /// pack behind the id is gone or replaced.
  Future<void> _forget(TestPack pack) async {
    _drafts.remove(pack.id);
    _done.remove(pack.id);
    _scores.remove(pack.id);
    await _prefs.remove('$_kDraft${pack.id}');
    await _prefs.remove('$_kDone${pack.id}');
    await _saveScores();
  }

  /// The test being worked on, which the home screen opens at.
  MockTest get currentTest =>
      tests[(_prefs.getInt(_kTest) ?? 0).clamp(0, tests.length - 1)];

  Future<void> chooseTest(MockTest test) async {
    final save = _prefs.setInt(_kTest, tests.indexOf(test));
    notifyListeners();
    await save;
  }

  /// Newest first.
  List<LoggedTest> get logs => List.unmodifiable(_logs.reversed);
  List<TestPack> get exams => [for (final test in tests) ...test.exams];
  List<TestPack> get imported => [
    for (final (pack, _) in _imported.values) pack,
  ];
  List<TestPack> get packs => [
    for (final test in tests) ...test.packs,
    ...imported,
  ];
  bool isImported(TestPack pack) => _imported.containsKey(pack.id);
  PackScore? scoreFor(TestPack pack) => _scores[pack.id];

  Future<void> addLog(LoggedTest log) async {
    _logs.add(log);
    notifyListeners();
    await _prefs.setStringList(_kLogs, [
      for (final l in _logs) jsonEncode(l.toJson()),
    ]);
  }

  /// Null on success, otherwise the reasons the pack was refused.
  Future<List<String>?> importPack(String raw) async {
    final (:pack, :problems) = parsePack(raw);
    if (pack == null) return problems;
    if ([
      ...exams,
      ...packs.where((p) => !isImported(p)),
    ].any((p) => p.id == pack.id)) {
      return ['Mã "${pack.id}" trùng với bộ có sẵn, hãy đổi "id"'];
    }
    await _forget(pack);
    _imported[pack.id] = (pack, raw);
    notifyListeners();
    await _savePacks();
    return null;
  }

  Future<void> removePack(TestPack pack) async {
    if (_imported.remove(pack.id) == null) return;
    notifyListeners();
    await _forget(pack);
    await _savePacks();
  }

  Future<void> _recordScore(TestPack pack, int correct) async {
    final best = _scores[pack.id]?.best ?? 0;
    _scores[pack.id] = (
      last: correct,
      best: correct > best ? correct : best,
      total: pack.questions.length,
    );
    notifyListeners();
    await _saveScores();
  }

  Future<void> _saveScores() => _prefs.setString(
    _kScores,
    jsonEncode({
      for (final e in _scores.entries)
        e.key: [e.value.last, e.value.best, e.value.total],
    }),
  );

  Future<void> _savePacks() => _prefs.setStringList(_kPacks, [
    for (final (_, raw) in _imported.values) raw,
  ]);
}
