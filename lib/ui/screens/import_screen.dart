import 'package:flutter/material.dart';

import '../../data/app_store.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';
import '../widgets/kit.dart';

/// Smallest pack that imports: one Part 5 question and one Part 7 passage.
const packTemplate = '''
{
  "id": "bo-de-cua-toi-01",
  "title": "Bộ đề của tôi",
  "stimuli": [
    {
      "id": "p1",
      "passages": [
        { "kind": "notice", "body": "The lobby will be closed on Monday." }
      ]
    }
  ],
  "questions": [
    {
      "number": 101,
      "part": 5,
      "skill": "grammarPreposition",
      "prompt": "The office is closed ------- Monday.",
      "choices": ["on", "in", "at", "to"],
      "correct": 0,
      "explanation": "Thứ trong tuần đi với on."
    },
    {
      "number": 147,
      "part": 7,
      "skill": "readScanning",
      "stimulus": "p1",
      "prompt": "When will the lobby be closed?",
      "choices": ["Sunday", "Monday", "Tuesday", "Friday"],
      "correct": 1
    }
  ]
}''';

class ImportScreen extends StatefulWidget {
  const ImportScreen({super.key, required this.store});

  final AppStore store;

  @override
  State<ImportScreen> createState() => _ImportScreenState();
}

class _ImportScreenState extends State<ImportScreen> {
  final _text = TextEditingController();
  List<String> _problems = const [];

  @override
  void dispose() {
    _text.dispose();
    super.dispose();
  }

  Future<void> _import() async {
    final problems = await widget.store.importPack(_text.text);
    if (!mounted) return;
    if (problems == null) {
      Navigator.of(context).pop();
    } else {
      setState(() => _problems = problems);
    }
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Scaffold(
      appBar: AppBar(title: const Text('Nhập bộ đề')),
      body: ListView(
        padding: const EdgeInsets.all(Metrics.md),
        children: [
          Text(
            'Dán nội dung JSON của bộ đề. Hiện hỗ trợ Part 2 đến 7. '
            '"correct" đếm từ 0, tức A là 0.',
            style: AppType.body.copyWith(color: scheme.onSurfaceVariant),
          ),
          const SizedBox(height: Metrics.md),
          TextField(
            controller: _text,
            minLines: 10,
            maxLines: 16,
            onChanged: (_) => setState(() => _problems = const []),
            style: AppType.caption.copyWith(color: scheme.onSurface),
            decoration: InputDecoration(
              hintText: '{ "id": ... }',
              border: OutlineInputBorder(
                borderRadius: BorderRadius.circular(Metrics.radiusSm),
              ),
            ),
          ),
          const SizedBox(height: Metrics.sm),
          AppButton(
            label: 'Điền mẫu',
            icon: Icons.content_paste_rounded,
            tone: ButtonTone.quiet,
            onTap: () => setState(() {
              _text.text = packTemplate;
              _problems = const [];
            }),
          ),
          const SizedBox(height: Metrics.sm),
          AppButton(
            label: 'Nhập',
            icon: Icons.download_done_rounded,
            onTap: _text.text.trim().isEmpty ? null : _import,
          ),
          for (final problem in _problems.take(20))
            Padding(
              padding: const EdgeInsets.only(top: Metrics.sm),
              child: Text(
                problem,
                style: AppType.body.copyWith(color: Palette.incorrect),
              ),
            ),
        ],
      ),
    );
  }
}
