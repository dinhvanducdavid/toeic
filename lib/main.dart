import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'data/app_store.dart';
import 'data/speech.dart';
import 'domain/error_log.dart';
import 'domain/exam_session.dart';
import 'domain/test_pack.dart';
import 'ui/screens/drill_result_screen.dart';
import 'ui/screens/exam_screen.dart';
import 'ui/screens/home_screen.dart';
import 'ui/screens/import_screen.dart';
import 'ui/screens/log_test_screen.dart';
import 'ui/screens/result_screen.dart';
import 'ui/screens/voice_test_screen.dart';
import 'ui/theme/app_theme.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setEnabledSystemUIMode(SystemUiMode.edgeToEdge);
  runApp(ToeicApp(store: await AppStore.load(), speech: DeviceSpeech()));
}

class ToeicApp extends StatelessWidget {
  const ToeicApp({super.key, required this.store, required this.speech});

  final AppStore store;
  final Speech speech;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'TOEIC',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light(),
      darkTheme: AppTheme.dark(),
      home: Builder(
        builder: (context) => ListenableBuilder(
          listenable: store,
          builder: (context, _) => HomeScreen(
            store: store,
            onLogTest: () => _logTest(context),
            onOpenLog: (log) => _push(context, _resultOf(log)),
            onOpenPack: (pack) => _openPack(context, pack),
            onTestVoices: () =>
                _push(context, VoiceTestScreen(store: store, speech: speech)),
            onImport: () => _push(context, ImportScreen(store: store)),
          ),
        ),
      ),
    );
  }

  Widget _resultOf(LoggedTest log) =>
      ResultScreen(result: log.toResult(), title: log.sourceName);

  Future<T?> _push<T>(BuildContext context, Widget screen) =>
      Navigator.of(context).push<T>(MaterialPageRoute(builder: (_) => screen));

  Future<void> _logTest(BuildContext context) async {
    final log = await _push<LoggedTest>(context, const LogTestScreen());
    if (log == null) return;
    await store.addLog(log);
    if (context.mounted) await _push(context, _resultOf(log));
  }

  /// Starts a fresh pack at once; otherwise asks what to do with the
  /// earlier sitting.
  Future<void> _openPack(BuildContext context, TestPack pack) async {
    final draft = store.draftFor(pack);
    final last = store.lastSessionFor(pack);
    if (draft == null && last == null) {
      return _sit(context, pack, ExamSession());
    }
    final open = await showModalBottomSheet<VoidCallback>(
      context: context,
      showDragHandle: true,
      builder: (sheet) => SafeArea(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            if (draft != null)
              ListTile(
                leading: const Icon(Icons.play_arrow_rounded),
                title: const Text('Làm tiếp'),
                subtitle: Text(
                  'Đã làm ${draft.answers.length}/${pack.questions.length} '
                  'câu${timeLeft(draft, pack)}',
                ),
                onTap: () =>
                    Navigator.of(sheet).pop(() => _sit(context, pack, draft)),
              ),
            ListTile(
              leading: const Icon(Icons.replay_rounded),
              title: const Text('Làm lại từ đầu'),
              subtitle: draft == null
                  ? null
                  : const Text('Bài đang làm dở sẽ bị xoá'),
              onTap: () =>
                  Navigator.of(sheet)
                      .pop(() => _sit(context, pack, ExamSession())),
            ),
            if (last != null)
              ListTile(
                leading: const Icon(Icons.fact_check_outlined),
                title: const Text('Xem lại bài đã nộp gần nhất'),
                onTap: () =>
                    Navigator.of(sheet).pop(() => _review(context, pack, last)),
              ),
          ],
        ),
      ),
    );
    if (context.mounted) open?.call();
  }

  Future<void> _sit(
    BuildContext context,
    TestPack pack,
    ExamSession session,
  ) async {
    final done = await _push<ExamSession>(
      context,
      ExamScreen(
        pack: pack,
        session: session,
        onSave: (session) => store.saveDraft(pack, session),
        speech: speech,
        voiceFor: store.voiceFor,
        padFor: store.padLayout,
        onPad: store.savePadLayout,
      ),
    );
    if (done == null) return;
    await store.finish(pack, done);
    if (context.mounted) await _review(context, pack, done);
  }

  Future<void> _review(
    BuildContext context,
    TestPack pack,
    ExamSession session,
  ) => _push(
    context,
    DrillResultScreen(
      pack: pack,
      result: session.toResult(pack),
      speech: speech,
      voiceFor: store.voiceFor,
    ),
  );
}
