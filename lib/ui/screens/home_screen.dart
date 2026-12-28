import 'package:flutter/material.dart';

import '../../data/app_store.dart';
import '../../domain/error_log.dart';
import '../../domain/exam_session.dart';
import '../../domain/scoring.dart';
import '../../domain/test_pack.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';
import '../widgets/kit.dart';

/// ", còn 12 phút", or nothing where there is no limit.
String timeLeft(ExamSession draft, TestPack pack) =>
    switch (draft.remainingIn(pack)) {
      final left? =>
        '${pack.hasListening ? ', Reading' : ','} còn ${left.inMinutes} phút',
      null => '',
    };

/// The dashboard: where you stand, what to do next, and past tests.
class HomeScreen extends StatelessWidget {
  const HomeScreen({
    super.key,
    required this.store,
    required this.onLogTest,
    required this.onOpenLog,
    required this.onOpenPack,
    required this.onImport,
    required this.onTestVoices,
    this.targetScore = 900,
  });

  final AppStore store;
  final VoidCallback onLogTest;
  final ValueChanged<LoggedTest> onOpenLog;
  final ValueChanged<TestPack> onOpenPack;
  final VoidCallback onImport;
  final VoidCallback onTestVoices;
  final int targetScore;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final logs = store.logs;
    final test = store.currentTest;
    final result = logs.isEmpty ? null : logs.first.toResult();
    final weaknesses = result?.weaknesses(take: 3) ?? const [];

    return Scaffold(
      body: SafeArea(
        bottom: false,
        child: ListView(
          padding: const EdgeInsets.fromLTRB(
            Metrics.md,
            Metrics.md,
            Metrics.md,
            Metrics.xxl,
          ),
          children: [
            Text(
              'Luyện TOEIC',
              style: AppType.titleLarge.copyWith(color: scheme.onSurface),
            ),
            const SizedBox(height: Metrics.md),
            _ScoreCard(result: result, target: targetScore),
            const SizedBox(height: Metrics.md),
            AppButton(
              label: 'Ghi lại bài vừa thi',
              icon: Icons.edit_note_rounded,
              onTap: onLogTest,
            ),
            if (weaknesses.isNotEmpty) ...[
              const SectionTitle('Điểm yếu cần xử lý'),
              for (final weakness in weaknesses)
                Padding(
                  padding: const EdgeInsets.only(bottom: Metrics.sm),
                  child: _WeaknessRow(
                    breakdown: weakness,
                    onTap: () => onOpenLog(logs.first),
                  ),
                ),
            ],
            const SizedBox(height: Metrics.lg),
            SegmentedButton<MockTest>(
              segments: [
                for (final test in store.tests)
                  ButtonSegment(value: test, label: Text('Đề ${test.number}')),
              ],
              selected: {test},
              showSelectedIcon: false,
              onSelectionChanged: (chosen) => store.chooseTest(chosen.single),
            ),
            const SectionTitle('Thi thử'),
            for (final exam in test.exams)
              _packRow(
                exam,
                note: !exam.hasListening
                    ? null
                    : exam.allowance == null
                    ? 'Audio phát một lần, tự chuyển câu như thi thật'
                    : 'Nghe trước, rồi Reading 75 phút',
              ),
            const SectionTitle('Phần đọc'),
            for (final pack in test.packs)
              if (!pack.hasListening) _packRow(pack),
            const SectionTitle('Phần nghe'),
            for (final pack in test.packs)
              if (pack.hasListening) _packRow(pack),
            AppButton(
              label: 'Nghe thử giọng đọc',
              icon: Icons.headphones_rounded,
              tone: ButtonTone.neutral,
              onTap: onTestVoices,
            ),
            SectionTitle(
              'Đề của bạn',
              action: 'Nhập bộ đề',
              onAction: onImport,
            ),
            for (final pack in store.imported) _packRow(pack),
            if (logs.isNotEmpty) ...[
              const SectionTitle('Bài đã ghi'),
              for (final log in logs)
                Padding(
                  padding: const EdgeInsets.only(bottom: Metrics.sm),
                  child: _LogRow(log: log, onTap: () => onOpenLog(log)),
                ),
            ],
          ],
        ),
      ),
    );
  }

  Widget _packRow(TestPack pack, {String? note}) => Padding(
    padding: const EdgeInsets.only(bottom: Metrics.sm),
    child: _PackRow(
      pack: pack,
      note: note,
      draft: store.draftFor(pack),
      score: store.scoreFor(pack),
      onTap: () => onOpenPack(pack),
      onRemove: store.isImported(pack) ? () => store.removePack(pack) : null,
    ),
  );
}

class _PackRow extends StatelessWidget {
  const _PackRow({
    required this.pack,
    required this.draft,
    required this.score,
    required this.onTap,
    this.onRemove,
    this.note,
  });

  final TestPack pack;
  final ExamSession? draft;
  final PackScore? score;
  final VoidCallback onTap;
  final VoidCallback? onRemove;
  final String? note;

  String get _status {
    if (draft case final draft?) {
      return 'Đang làm dở · ${draft.answers.length}/${pack.questions.length} '
          'câu${timeLeft(draft, pack)}';
    }
    if (score case final score?) {
      return 'Gần nhất ${score.last}/${score.total} · cao nhất ${score.best}';
    }
    final minutes = pack.hasListening ? null : pack.allowance?.inMinutes;
    return '${pack.questions.length} câu'
        '${minutes == null ? '' : ' · $minutes phút'} · chưa làm';
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return AppCard(
      onTap: onTap,
      child: Row(
        children: [
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  pack.title,
                  style: AppType.bodyStrong.copyWith(color: scheme.onSurface),
                ),
                Text(
                  note == null ? _status : '$_status\n$note',
                  style: AppType.caption.copyWith(
                    color: scheme.onSurfaceVariant,
                  ),
                ),
              ],
            ),
          ),
          if (onRemove != null)
            IconButton(
              onPressed: onRemove,
              icon: const Icon(Icons.delete_outline_rounded),
              tooltip: 'Xoá bộ đề',
            ),
          Icon(Icons.play_arrow_rounded, color: scheme.primary),
        ],
      ),
    );
  }
}

class _LogRow extends StatelessWidget {
  const _LogRow({required this.log, required this.onTap});

  final LoggedTest log;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final d = log.takenAt;
    return AppCard(
      onTap: onTap,
      child: Row(
        children: [
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  log.sourceName.isEmpty ? 'Không tên' : log.sourceName,
                  style: AppType.bodyStrong.copyWith(color: scheme.onSurface),
                ),
                Text(
                  '${d.day}/${d.month}/${d.year} · '
                  'sai ${log.mistakes.length} câu',
                  style: AppType.caption.copyWith(
                    color: scheme.onSurfaceVariant,
                  ),
                ),
              ],
            ),
          ),
          Text(
            '~${log.totalScore}',
            style: AppType.numeric(
              17,
              weight: 700,
            ).copyWith(color: scheme.onSurface),
          ),
        ],
      ),
    );
  }
}

/// Current estimate and distance to target.
///
/// The gap to the goal is the number people actually check, so it is stated
/// in points rather than left to be worked out from two scores.
class _ScoreCard extends StatelessWidget {
  const _ScoreCard({required this.result, required this.target});

  final TestResult? result;
  final int target;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;

    if (result == null) {
      return AppCard(
        elevated: true,
        padding: const EdgeInsets.all(Metrics.lg),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              'Chưa có dữ liệu',
              style: AppType.title.copyWith(color: scheme.onSurface),
            ),
            const SizedBox(height: Metrics.sm),
            Text(
              'Làm xong một đề ở bất kỳ đâu, nhập số các câu sai để biết '
              'bạn đang mất điểm ở dạng câu nào.',
              style: AppType.body.copyWith(color: scheme.onSurfaceVariant),
            ),
          ],
        ),
      );
    }

    final score = result!.totalScore;
    final gap = target - score;
    final colour = Palette.forScore(score);

    return AppCard(
      elevated: true,
      accent: colour,
      padding: const EdgeInsets.all(Metrics.lg),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'ĐIỂM ƯỚC TÍNH',
                      style: AppType.overline.copyWith(color: colour),
                    ),
                    const SizedBox(height: 6),
                    Row(
                      crossAxisAlignment: CrossAxisAlignment.baseline,
                      textBaseline: TextBaseline.alphabetic,
                      children: [
                        Text(
                          '$score',
                          style: AppType.scoreLarge.copyWith(
                            color: scheme.onSurface,
                          ),
                        ),
                        const SizedBox(width: 6),
                        Text(
                          '/ 990',
                          style: AppType.body.copyWith(
                            color: scheme.onSurfaceVariant,
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
              StatusChip(label: Palette.scoreLabel(score), colour: colour),
            ],
          ),
          const SizedBox(height: Metrics.md),
          StatBar(
            label: gap > 0
                ? 'Còn $gap điểm nữa đến mục tiêu'
                : 'Đã đạt mục tiêu',
            correct: score,
            total: target,
            colour: colour,
            trailing: 'MT $target',
          ),
          const SizedBox(height: Metrics.md),
          Row(
            children: [
              Expanded(
                child: _MiniStat(
                  label: 'Listening',
                  value: '${result!.listeningScore}',
                ),
              ),
              Container(width: 1, height: 28, color: scheme.outline),
              Expanded(
                child: _MiniStat(
                  label: 'Reading',
                  value: '${result!.readingScore}',
                ),
              ),
              Container(width: 1, height: 28, color: scheme.outline),
              Expanded(
                child: _MiniStat(
                  label: 'Câu sai',
                  value: '${result!.mistakes.length}',
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}

class _MiniStat extends StatelessWidget {
  const _MiniStat({required this.label, required this.value});

  final String label;
  final String value;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Column(
      children: [
        Text(
          value,
          style: AppType.numeric(
            19,
            weight: 700,
          ).copyWith(color: scheme.onSurface),
        ),
        Text(
          label,
          style: AppType.caption.copyWith(color: scheme.onSurfaceVariant),
        ),
      ],
    );
  }
}

class _WeaknessRow extends StatelessWidget {
  const _WeaknessRow({required this.breakdown, required this.onTap});

  final VoidCallback onTap;

  final SkillBreakdown breakdown;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final colour = Palette.forPart(breakdown.skill.part.number);

    return AppCard(
      onTap: onTap,
      padding: const EdgeInsets.all(Metrics.md),
      child: Row(
        children: [
          Container(
            width: 44,
            height: 44,
            decoration: BoxDecoration(
              color: colour.withValues(alpha: 0.14),
              borderRadius: BorderRadius.circular(Metrics.radiusSm),
            ),
            child: Center(
              child: Text(
                'P${breakdown.skill.part.number}',
                style: AppType.numeric(15, weight: 700).copyWith(color: colour),
              ),
            ),
          ),
          const SizedBox(width: Metrics.sm + 2),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  breakdown.skill.label,
                  style: AppType.bodyStrong.copyWith(color: scheme.onSurface),
                ),
                Text(
                  'sai ${breakdown.wrong} câu',
                  style: AppType.caption.copyWith(
                    color: scheme.onSurfaceVariant,
                  ),
                ),
              ],
            ),
          ),
          Text(
            '+${breakdown.pointsAvailable}',
            style: AppType.numeric(
              16,
              weight: 700,
            ).copyWith(color: Palette.gold),
          ),
          Icon(Icons.chevron_right_rounded, color: scheme.onSurfaceVariant),
        ],
      ),
    );
  }
}
