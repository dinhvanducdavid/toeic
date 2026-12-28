import 'package:flutter/material.dart';

import '../../data/app_store.dart';
import '../../data/speech.dart';
import '../../domain/test_pack.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';
import '../widgets/kit.dart';

const _accents = ['en-US', 'en-GB', 'en-AU', 'en-CA'];

/// Short originals chosen to expose what synthetic voices get wrong:
/// question intonation, numbers and times, names, contrast.
const _samples = {
  'Part 2': [
    'Where should I leave the signed contracts?',
    "A. On Ms. Patel's desk, please.",
    'B. Yes, I read them twice.',
    'C. By the end of the month.',
  ],
  'Part 4': [
    'Attention, passengers on Flight 482 to Vancouver. Because of a late '
        'arrival, your departure has been moved from 6:15 to 7:40 P.M.',
    'The gate has also changed. Please go to Gate B13, not B30, where our '
        'staff will hand out meal vouchers. We apologize for the delay, and '
        'we thank you for your patience.',
  ],
};

const _dialogue = [
  (true, 'Hi, Daniel. Did the printer ever send us the revised brochures?'),
  (
    false,
    'They did, but the prices on page four are still wrong. I was just about '
        'to call them.',
  ),
  (
    true,
    "Oh, no. The trade fair's on Thursday! Can they reprint them by then?",
  ),
  (
    false,
    "If we approve the new file by noon, yes. Otherwise, we'll have to hand "
        'out last year’s.',
  ),
];

/// Lets the learner judge this phone's voices, and pick the ones to use.
class VoiceTestScreen extends StatefulWidget {
  const VoiceTestScreen({super.key, required this.store, required this.speech});

  final AppStore store;
  final Speech speech;

  @override
  State<VoiceTestScreen> createState() => _VoiceTestScreenState();
}

class _VoiceTestScreenState extends State<VoiceTestScreen> {
  List<DeviceVoice>? _voices;
  bool _failed = false;
  String _sample = _samples.keys.first;
  double _speed = 1;

  /// What is playing: a voice name, or 'dialogue'.
  String? _playing;

  /// Goes up whenever playback is stopped or replaced, so a superseded
  /// script notices and does not carry on with its next line.
  int _run = 0;

  late final AppLifecycleListener _lifecycle;

  @override
  void initState() {
    super.initState();
    _lifecycle = AppLifecycleListener(
      onHide: _stop,
      // Voices may have been downloaded in the meantime.
      onShow: _load,
    );
    _load();
  }

  Future<void> _load() async {
    if (_failed) setState(() => _failed = false);
    try {
      final voices = await widget.speech.voices();
      if (mounted) setState(() => _voices = voices);
    } on Object {
      if (mounted) setState(() => _failed = true);
    }
  }

  @override
  void dispose() {
    _run++;
    widget.speech.stop();
    _lifecycle.dispose();
    super.dispose();
  }

  void _stop() {
    _run++;
    widget.speech.stop();
    if (mounted) setState(() => _playing = null);
  }

  Future<void> _play(String id, List<(DeviceVoice, String)> lines) async {
    if (_playing == id) return _stop();
    final run = ++_run;
    setState(() => _playing = id);
    try {
      await widget.speech.stop();
      for (final (voice, text) in lines) {
        if (run != _run) return;
        await widget.speech.say(text, voice, speed: _speed);
        if (run != _run) return;
        await Future<void>.delayed(const Duration(milliseconds: 450));
      }
    } on Object {
      if (mounted && run == _run) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('Không phát được giọng này')),
        );
      }
    }
    if (mounted && run == _run) setState(() => _playing = null);
  }

  Future<void> _openSettings() async {
    final opened = await widget.speech.openSettings();
    if (!opened && mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Hãy mở Cài đặt Android và tìm "chuyển văn bản"'),
        ),
      );
    }
  }

  /// The first accent with a chosen voice of this gender.
  DeviceVoice? _picked({required bool female}) {
    for (final locale in _accents) {
      final name = widget.store.voiceFor(
        VoiceSpec(locale: locale, female: female),
      );
      for (final voice in _voices ?? const <DeviceVoice>[]) {
        if (voice.name == name) return voice;
      }
    }
    return null;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Nghe thử giọng đọc')),
      body: ListenableBuilder(
        listenable: widget.store,
        builder: (context, _) => _failed || (_voices?.isEmpty ?? false)
            ? _empty(context)
            : _voices == null
            ? const Center(child: CircularProgressIndicator())
            : _list(context, _voices!),
      ),
    );
  }

  Widget _empty(BuildContext context) => Padding(
    padding: const EdgeInsets.all(Metrics.lg),
    child: Column(
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        const Text(
          'Không lấy được giọng đọc nào. Kiểm tra mục chuyển văn bản thành '
          'giọng nói trong cài đặt Android.',
          textAlign: TextAlign.center,
        ),
        const SizedBox(height: Metrics.md),
        AppButton(label: 'Thử lại', onTap: _load),
      ],
    ),
  );

  Widget _list(BuildContext context, List<DeviceVoice> all) {
    final scheme = Theme.of(context).colorScheme;
    final note = AppType.body.copyWith(color: scheme.onSurfaceVariant);
    final woman = _picked(female: true), man = _picked(female: false);

    return ListView(
      padding: const EdgeInsets.fromLTRB(
        Metrics.md,
        Metrics.sm,
        Metrics.md,
        Metrics.xxl,
      ),
      children: [
        Text(
          'Bấm vào giọng để nghe. Với mỗi vùng, chọn một giọng nữ và một '
          'giọng nam nghe tự nhiên nhất.',
          style: note,
        ),
        const SizedBox(height: Metrics.md),
        SegmentedButton<String>(
          segments: [
            for (final name in _samples.keys)
              ButtonSegment(value: name, label: Text('Mẫu $name')),
          ],
          selected: {_sample},
          onSelectionChanged: (value) {
            _stop();
            setState(() => _sample = value.single);
          },
        ),
        const SizedBox(height: Metrics.sm),
        SegmentedButton<double>(
          segments: const [
            ButtonSegment(value: 0.85, label: Text('0.85×')),
            ButtonSegment(value: 1, label: Text('1×')),
            ButtonSegment(value: 1.15, label: Text('1.15×')),
          ],
          selected: {_speed},
          onSelectionChanged: (value) {
            _stop();
            setState(() => _speed = value.single);
          },
        ),
        const SectionTitle('Hội thoại Part 3'),
        AppButton(
          label: _playing == 'dialogue' ? 'Dừng' : 'Nghe hai người nói',
          icon: _playing == 'dialogue'
              ? Icons.stop_rounded
              : Icons.forum_outlined,
          onTap: woman == null || man == null
              ? null
              : () => _play('dialogue', [
                  for (final (female, text) in _dialogue)
                    (female ? woman : man, text),
                ]),
        ),
        if (woman == null || man == null)
          Padding(
            padding: const EdgeInsets.only(top: Metrics.sm),
            child: Text(
              'Chọn ít nhất một giọng nữ và một giọng nam để nghe.',
              style: note,
            ),
          ),
        if (all.any((v) => !v.installed && _accents.any(v.isFor))) ...[
          const SizedBox(height: Metrics.md),
          AppButton(
            label: 'Tải thêm giọng',
            icon: Icons.download_rounded,
            tone: ButtonTone.neutral,
            onTap: _openSettings,
          ),
        ],
        for (final locale in _accents) ...[
          SectionTitle(
            'Giọng ${VoiceSpec(locale: locale, female: true).accentLabel}',
          ),
          if (voicesFor(locale, all) case final voices when voices.isNotEmpty)
            for (final (i, voice) in voices.indexed)
              Padding(
                padding: const EdgeInsets.only(bottom: Metrics.sm),
                child: _VoiceRow(
                  title: 'Giọng ${i + 1}',
                  voice: voice,
                  playing: _playing == voice.name,
                  store: widget.store,
                  locale: locale,
                  onTap: () => _play(voice.name, [
                    for (final line in _samples[_sample]!) (voice, line),
                  ]),
                ),
              )
          else
            Text(
              all.any((v) => v.isFor(locale))
                  ? 'Có giọng vùng này nhưng chưa tải về máy.'
                  : 'Điện thoại này không có giọng vùng này.',
              style: note,
            ),
        ],
      ],
    );
  }
}

class _VoiceRow extends StatelessWidget {
  const _VoiceRow({
    required this.title,
    required this.voice,
    required this.playing,
    required this.store,
    required this.locale,
    required this.onTap,
  });

  final String title;
  final DeviceVoice voice;
  final bool playing;
  final AppStore store;
  final String locale;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return AppCard(
      accent: playing ? Palette.correct : null,
      onTap: onTap,
      child: Row(
        children: [
          Icon(
            playing ? Icons.stop_rounded : Icons.play_arrow_rounded,
            color: scheme.primary,
          ),
          const SizedBox(width: Metrics.sm),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  title,
                  style: AppType.bodyStrong.copyWith(color: scheme.onSurface),
                ),
                Text(
                  voice.needsNetwork ? '${voice.name} · cần mạng' : voice.name,
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: AppType.caption.copyWith(
                    color: scheme.onSurfaceVariant,
                  ),
                ),
              ],
            ),
          ),
          for (final female in [true, false])
            Padding(
              padding: const EdgeInsets.only(left: Metrics.sm),
              child: ChoiceChip(
                label: Text(female ? 'Nữ' : 'Nam'),
                showCheckmark: false,
                selected:
                    store.voiceFor(VoiceSpec(locale: locale, female: female)) ==
                    voice.name,
                onSelected: (on) => store.chooseVoice(
                  VoiceSpec(locale: locale, female: female),
                  on ? voice.name : null,
                ),
              ),
            ),
        ],
      ),
    );
  }
}
