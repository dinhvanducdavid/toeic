import 'package:flutter/material.dart';

import '../../data/speech.dart';
import '../../domain/scoring.dart';
import '../../domain/skill.dart';
import '../../domain/test_pack.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';
import '../widgets/audio_bar.dart';
import '../widgets/kit.dart';
import '../widgets/photo_card.dart';

/// Result and review of one sitting.
///
/// Only a full Reading section gets a scaled score, and only as a range:
/// thirty questions of one part cannot support one at all.
class DrillResultScreen extends StatefulWidget {
  const DrillResultScreen({
    super.key,
    required this.pack,
    required this.result,
    required this.speech,
    required this.voiceFor,
  });

  final TestPack pack;
  final TestResult result;
  final Speech speech;
  final String? Function(VoiceSpec) voiceFor;

  @override
  State<DrillResultScreen> createState() => _DrillResultScreenState();
}

class _DrillResultScreenState extends State<DrillResultScreen> {
  late bool _onlyMistakes = widget.result.mistakes.isNotEmpty;
  late final _player = ScriptPlayer(widget.speech, widget.voiceFor);
  late final _lifecycle = AppLifecycleListener(onHide: _player.stop);

  @override
  void initState() {
    super.initState();
    _lifecycle; // Late fields start on first use; this one must listen now.
  }

  @override
  void dispose() {
    _lifecycle.dispose();
    _player.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final result = widget.result;
    final byNumber = {for (final a in result.attempts) a.questionNumber: a};
    final shown = [
      for (final q in widget.pack.questions)
        if (!_onlyMistakes || !byNumber[q.number]!.isCorrect) q,
    ];
    final minutes = result.duration.inMinutes;
    final seconds = result.duration.inSeconds % 60;

    return Scaffold(
      appBar: AppBar(title: const Text('Kết quả')),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(
          Metrics.md,
          Metrics.sm,
          Metrics.md,
          Metrics.xxl,
        ),
        children: [
          AppCard(
            elevated: true,
            padding: const EdgeInsets.all(Metrics.lg),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  '${result.correctCount}/${result.attempts.length} câu đúng',
                  style: AppType.titleLarge.copyWith(color: scheme.onSurface),
                ),
                const SizedBox(height: 4),
                Text(
                  '$minutes phút $seconds giây'
                  '${result.blankCount > 0 ? ' · bỏ trống ${result.blankCount}' : ''}',
                  style: AppType.body.copyWith(color: scheme.onSurfaceVariant),
                ),
                _Estimate(pack: widget.pack, result: result),
                const SizedBox(height: Metrics.md),
                for (final b in result.bySkill().values)
                  Padding(
                    padding: const EdgeInsets.only(bottom: Metrics.sm),
                    child: StatBar(
                      label: b.skill.label,
                      correct: b.correct,
                      total: b.total,
                    ),
                  ),
              ],
            ),
          ),
          SectionTitle(
            _onlyMistakes ? 'Câu sai' : 'Tất cả câu',
            action: result.mistakes.isEmpty
                ? null
                : (_onlyMistakes ? 'Xem tất cả' : 'Chỉ câu sai'),
            onAction: () => setState(() => _onlyMistakes = !_onlyMistakes),
          ),
          for (final q in shown)
            Padding(
              padding: const EdgeInsets.only(bottom: Metrics.sm),
              child: _ReviewCard(
                question: q,
                attempt: byNumber[q.number]!,
                pack: widget.pack,
                player: _player,
              ),
            ),
        ],
      ),
    );
  }
}

/// Estimated score for each section sat in full, and where the 75 minutes
/// of Reading went.
class _Estimate extends StatelessWidget {
  const _Estimate({required this.pack, required this.result});

  final TestPack pack;
  final TestResult result;

  /// A split of the 75 minutes that leaves Part 7 its 57.
  static const _plan = {Part.part5: 10, Part.part6: 8, Part.part7: 57};

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final parts = result.byPart();
    int correct(Section section) => parts.entries
        .where((e) => e.key.section == section)
        .fold(0, (sum, e) => sum + e.value.$1);
    final listening = pack.isFull(Section.listening)
        ? ScoreScale.band(ScoreScale.listening(correct(Section.listening)))
        : null;
    final reading = pack.isFull(Section.reading)
        ? ScoreScale.band(ScoreScale.reading(correct(Section.reading)))
        : null;
    if (listening == null && reading == null) return const SizedBox();

    Widget score(String name, (int, int) band) => Text(
      'Điểm $name ước tính ${band.$1}–${band.$2}',
      style: AppType.subtitle.copyWith(color: Palette.gold),
    );

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const SizedBox(height: Metrics.md),
        if (listening != null && reading != null)
          score('tổng', (listening.$1 + reading.$1, listening.$2 + reading.$2)),
        if (listening != null) score('Listening', listening),
        if (reading != null) score('Reading', reading),
        const SizedBox(height: Metrics.sm),
        for (final MapEntry(key: part, value: (right, total)) in parts.entries)
          Text(
            '${part.label}: $right/$total'
            '${reading != null && _plan[part] != null ? ' · ${_spent(part)} phút (mốc ${_plan[part]} phút)' : ''}',
            style: AppType.body.copyWith(color: scheme.onSurfaceVariant),
          ),
      ],
    );
  }

  int _spent(Part part) {
    final time = result.attempts
        .where((a) => a.part == part)
        .fold(Duration.zero, (sum, a) => sum + a.timeSpent);
    return (time.inSeconds / 60).round();
  }
}

class _ReviewCard extends StatelessWidget {
  const _ReviewCard({
    required this.question,
    required this.attempt,
    required this.pack,
    required this.player,
  });

  final Question question;
  final Attempt attempt;
  final TestPack pack;
  final ScriptPlayer player;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final stimulus = pack.stimulusFor(question);
    final prompt = pack.promptOf(question);
    final choices = pack.choicesOf(question);
    final (status, colour) = attempt.isBlank
        ? ('Bỏ trống', Palette.blank)
        : attempt.isCorrect
        ? ('Đúng', Palette.correct)
        : ('Sai', Palette.incorrect);

    return AppCard(
      accent: colour,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Text(
                'Câu ${question.number}',
                style: AppType.numeric(14)
                    .copyWith(color: scheme.onSurfaceVariant),
              ),
              const SizedBox(width: Metrics.sm),
              StatusChip(label: status, colour: colour),
              const Spacer(),
              Text(
                '${attempt.timeSpent.inSeconds}s',
                style: AppType.numeric(13)
                    .copyWith(color: scheme.onSurfaceVariant),
              ),
            ],
          ),
          if (stimulus?.imagePath case final path?) ...[
            const SizedBox(height: Metrics.sm),
            PhotoCard(path: path),
          ],
          if (stimulus != null && stimulus.script.isNotEmpty) ...[
            const SizedBox(height: Metrics.sm),
            AudioBar(player: player, stimulus: stimulus),
          ],
          // In Part 2 the script is the question itself, shown below.
          if (stimulus != null &&
              stimulus.script.isNotEmpty &&
              question.isPrinted)
            ExpansionTile(
              tilePadding: EdgeInsets.zero,
              title: Text(
                'Lời thoại',
                style: AppType.label.copyWith(color: scheme.primary),
              ),
              children: [
                for (final line in stimulus.script)
                  Padding(
                    padding: const EdgeInsets.only(bottom: Metrics.sm),
                    child: Text.rich(
                      TextSpan(
                        children: [
                          TextSpan(
                            text: '${_speaker(stimulus, line.speakerId)}: ',
                            style: const TextStyle(fontWeight: FontWeight.w700),
                          ),
                          TextSpan(text: line.text),
                        ],
                      ),
                      style: AppType.body,
                    ),
                  ),
              ],
            ),
          for (final passage in stimulus?.passages ?? const <Passage>[])
            ExpansionTile(
              tilePadding: EdgeInsets.zero,
              title: Text(
                passage.heading ?? 'Xem bài đọc',
                style: AppType.label.copyWith(color: scheme.primary),
              ),
              children: [Text(passage.body, style: AppType.body)],
            ),
          const SizedBox(height: Metrics.sm),
          if (prompt.isNotEmpty)
            Text(
              prompt,
              style: AppType.bodyStrong.copyWith(color: scheme.onSurface),
            ),
          const SizedBox(height: Metrics.sm),
          for (var i = 0; i < choices.length; i++)
            _ChoiceLine(
              text: '${String.fromCharCode(65 + i)}. ${choices[i]}',
              correct: i == question.correctIndex,
              chosen: i == attempt.chosenIndex,
            ),
          if (question.explanation.isNotEmpty) ...[
            const SizedBox(height: Metrics.sm),
            Text(
              question.explanation,
              style: AppType.body.copyWith(color: scheme.onSurfaceVariant),
            ),
          ],
        ],
      ),
    );
  }

  static String _speaker(Stimulus stimulus, String id) {
    final voice = stimulus.speakers[id]!;
    return '${voice.female ? 'Nữ' : 'Nam'} (${voice.accentLabel})';
  }
}

class _ChoiceLine extends StatelessWidget {
  const _ChoiceLine({
    required this.text,
    required this.correct,
    required this.chosen,
  });

  final String text;
  final bool correct;
  final bool chosen;

  @override
  Widget build(BuildContext context) {
    final colour = correct
        ? Palette.correct
        : chosen
        ? Palette.incorrect
        : Theme.of(context).colorScheme.onSurfaceVariant;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 2),
      child: Row(
        children: [
          SizedBox(
            width: 22,
            child: correct
                ? Icon(Icons.check_rounded, size: 16, color: colour)
                : chosen
                ? Icon(Icons.close_rounded, size: 16, color: colour)
                : null,
          ),
          Expanded(
            child: Text(text, style: AppType.body.copyWith(color: colour)),
          ),
        ],
      ),
    );
  }
}
