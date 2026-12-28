import 'package:flutter/material.dart';

import '../../domain/scoring.dart';
import '../../domain/skill.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';
import '../widgets/kit.dart';
import '../widgets/score_ring.dart';

/// The screen that has to justify 120 minutes.
///
/// Ordered by what a learner actually wants, in order: the number, then how
/// it splits, then — the part that makes this app worth using — *what to do
/// tomorrow*. A score with no next action is just a verdict.
class ResultScreen extends StatelessWidget {
  const ResultScreen({super.key, required this.result, this.title = ''});

  final TestResult result;

  /// Where the test came from.
  final String title;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final (low, high) = result.totalBand;
    final weaknesses = result.weaknesses();
    final parts = result.byPart();

    var row = 0;

    return Scaffold(
      body: CustomScrollView(
        slivers: [
          SliverAppBar(
            pinned: true,
            title: Text(title.isEmpty ? 'Kết quả' : title),
          ),
          SliverPadding(
            padding: const EdgeInsets.fromLTRB(
              Metrics.md,
              0,
              Metrics.md,
              Metrics.xxl,
            ),
            sliver: SliverList(
              delegate: SliverChildListDelegate([
                Stagger(
                  index: row++,
                  child: Center(
                    child: Column(
                      children: [
                        const SizedBox(height: Metrics.md),
                        ScoreRing(score: result.totalScore),
                        const SizedBox(height: Metrics.md),
                        // Presented as a range, not a point. A practice test
                        // is not a calibrated form and pretending otherwise
                        // would be false precision.
                        Text(
                          'Ước tính $low – $high',
                          style: AppType.body.copyWith(
                            color: scheme.onSurfaceVariant,
                          ),
                        ),
                        if (!result.wasExamMode) ...[
                          const SizedBox(height: Metrics.sm),
                          const StatusChip(
                            label: 'Chế độ luyện tập · không tính vào tiến độ',
                            icon: Icons.info_outline_rounded,
                          ),
                        ],
                      ],
                    ),
                  ),
                ),

                const SizedBox(height: Metrics.lg),
                Stagger(
                  index: row++,
                  child: Row(
                    children: [
                      Expanded(
                        child: _SectionScore(
                          label: 'Listening',
                          scaled: result.listeningScore,
                          raw: result.listeningRaw,
                          colour: Palette.forPart(3),
                        ),
                      ),
                      const SizedBox(width: Metrics.sm),
                      Expanded(
                        child: _SectionScore(
                          label: 'Reading',
                          scaled: result.readingScore,
                          raw: result.readingRaw,
                          colour: Palette.forPart(7),
                        ),
                      ),
                    ],
                  ),
                ),

                // The pacing warning comes before the skill breakdown: if
                // they ran out of time, that is the headline, not grammar.
                if (result.ranOutOfTime) ...[
                  const SizedBox(height: Metrics.md),
                  Stagger(index: row++, child: const _TimeWarning()),
                ],

                Stagger(
                  index: row++,
                  child: const SectionTitle('Nên luyện gì tiếp'),
                ),
                if (weaknesses.isEmpty)
                  Stagger(
                    index: row++,
                    child: AppCard(
                      child: Row(
                        children: [
                          const Icon(
                            Icons.check_circle_outline_rounded,
                            color: Palette.correct,
                          ),
                          const SizedBox(width: Metrics.sm),
                          Expanded(
                            child: Text(
                              'Chưa có dạng câu nào sai từ 3 lần trở lên. '
                              'Ghi thêm vài đề để thấy xu hướng.',
                              style: AppType.body.copyWith(
                                color: scheme.onSurfaceVariant,
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  )
                else
                  for (final weakness in weaknesses)
                    Stagger(
                      index: row++,
                      child: Padding(
                        padding: const EdgeInsets.only(bottom: Metrics.sm),
                        child: _WeaknessCard(breakdown: weakness),
                      ),
                    ),

                Stagger(index: row++, child: const SectionTitle('Theo phần')),
                Stagger(
                  index: row++,
                  child: AppCard(
                    child: Column(
                      children: [
                        for (final part in Part.values)
                          if (parts[part] case (final correct, final total))
                            Padding(
                              padding: EdgeInsets.only(
                                bottom: part == Part.part7 ? 0 : Metrics.md,
                              ),
                              child: StatBar(
                                label:
                                    '${part.label} · '
                                    '${_partName(part)}',
                                correct: correct,
                                total: total,
                                colour: Palette.forPart(part.number),
                              ),
                            ),
                      ],
                    ),
                  ),
                ),

                const SizedBox(height: Metrics.lg),
                Stagger(
                  index: row++,
                  child: AppButton(
                    label: 'Về trang chủ',
                    tone: ButtonTone.quiet,
                    onTap: () => Navigator.of(context).maybePop(),
                  ),
                ),
              ]),
            ),
          ),
        ],
      ),
    );
  }

  static String _partName(Part part) => switch (part) {
    Part.part1 => 'Hình ảnh',
    Part.part2 => 'Hỏi đáp',
    Part.part3 => 'Hội thoại',
    Part.part4 => 'Bài nói',
    Part.part5 => 'Ngữ pháp',
    Part.part6 => 'Điền đoạn văn',
    Part.part7 => 'Đọc hiểu',
  };
}

class _SectionScore extends StatelessWidget {
  const _SectionScore({
    required this.label,
    required this.scaled,
    required this.raw,
    required this.colour,
  });

  final String label;
  final int scaled;
  final int raw;
  final Color colour;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return AppCard(
      accent: colour,
      padding: const EdgeInsets.all(Metrics.md),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            label.toUpperCase(),
            style: AppType.overline.copyWith(color: colour),
          ),
          const SizedBox(height: Metrics.sm),
          Text(
            '$scaled',
            style: AppType.scoreLarge.copyWith(color: scheme.onSurface),
          ),
          Text(
            'đúng $raw/100',
            style: AppType.caption.copyWith(color: scheme.onSurfaceVariant),
          ),
        ],
      ),
    );
  }
}

/// Shown when the answer sheet ends in a run of blanks.
///
/// Deliberately framed as a strategy problem rather than a failure: running
/// out of time means the easy questions at the end were never seen, which is
/// the cheapest thing in the whole test to fix.
class _TimeWarning extends StatelessWidget {
  const _TimeWarning();

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return AppCard(
      accent: Palette.flag,
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Icon(Icons.timer_outlined, color: Palette.flag),
          const SizedBox(width: Metrics.sm),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'Bạn hết giờ ở Part 7',
                  style: AppType.subtitle.copyWith(color: Palette.flag),
                ),
                const SizedBox(height: 4),
                Text(
                  'Ít nhất 5 trong 10 câu cuối bị bỏ trống. '
                  'Lần sau, khi còn 2 phút hãy tô hết các câu trống: '
                  'TOEIC không trừ điểm đoán sai.',
                  style: AppType.body.copyWith(color: scheme.onSurfaceVariant),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

/// One weakness, with the points it is worth and what to do about it.
class _WeaknessCard extends StatelessWidget {
  const _WeaknessCard({required this.breakdown});

  final SkillBreakdown breakdown;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final colour = Palette.forPart(breakdown.skill.part.number);

    return AppCard(
      accent: colour,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              StatusChip(label: breakdown.skill.part.label, colour: colour),
              const Spacer(),
              // The reason to care, stated in the only unit that matters.
              Text(
                '+${breakdown.pointsAvailable} điểm',
                style: AppType.numeric(
                  15,
                  weight: 700,
                ).copyWith(color: Palette.gold),
              ),
            ],
          ),
          const SizedBox(height: Metrics.sm),
          Text(
            breakdown.skill.label,
            style: AppType.subtitle.copyWith(color: scheme.onSurface),
          ),
          const SizedBox(height: 4),
          Text(
            'Sai ${breakdown.wrong} câu',
            style: AppType.caption.copyWith(color: scheme.onSurfaceVariant),
          ),
          const SizedBox(height: Metrics.sm),
          Container(
            padding: const EdgeInsets.all(Metrics.sm),
            decoration: BoxDecoration(
              color: scheme.surfaceContainerHigh,
              borderRadius: BorderRadius.circular(Metrics.radiusSm),
            ),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Icon(
                  Icons.lightbulb_outline_rounded,
                  size: 16,
                  color: Palette.gold,
                ),
                const SizedBox(width: 6),
                Expanded(
                  child: Text(
                    breakdown.skill.hint,
                    style: AppType.caption.copyWith(
                      color: scheme.onSurfaceVariant,
                    ),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
