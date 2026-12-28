import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../../domain/error_log.dart';
import '../../domain/skill.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';
import '../widgets/kit.dart';

/// Log a test taken somewhere else.
///
/// Designed around one number: this has to take under three minutes for
/// twenty mistakes, or it will not survive contact with a real study
/// routine. That drives every decision here —
///
///  * the number pad is the whole first screen, because typing "14 27 31" is
///    faster than hunting through a 200-cell grid;
///  * the part is inferred from the number, so it is never asked;
///  * the skill picker only offers the tags that part can have, which is
///    five or six, not twenty-eight;
///  * notes and vocabulary are optional and collapsed, so the fast path
///    stays fast.
class LogTestScreen extends StatefulWidget {
  const LogTestScreen({super.key});

  @override
  State<LogTestScreen> createState() => _LogTestScreenState();
}

class _LogTestScreenState extends State<LogTestScreen> {
  final _numbers = <int>{};
  final _classified = <int, Skill>{};
  final _blanks = <int>{};
  final _entry = TextEditingController();
  final _source = TextEditingController(text: 'TOEIC4U · Target 900+');

  int _step = 0;

  List<int> get _sorted => _numbers.toList()..sort();

  /// Parses whatever the learner typed. Accepts spaces, commas, newlines and
  /// ranges like "151-155", because reading wrong numbers off a result page
  /// produces all of those.
  void _parse(String raw) {
    final found = <int>{};
    for (final token in raw.split(RegExp(r'[^0-9\-]+'))) {
      if (token.isEmpty) continue;
      final range = token.split('-');
      if (range.length == 2) {
        final from = int.tryParse(range[0]);
        final to = int.tryParse(range[1]);
        if (from != null && to != null && from <= to) {
          for (var n = from; n <= to; n++) {
            if (n >= 1 && n <= 200) found.add(n);
          }
        }
        continue;
      }
      final n = int.tryParse(token);
      if (n != null && n >= 1 && n <= 200) found.add(n);
    }
    setState(() {
      _numbers
        ..clear()
        ..addAll(found);
      _classified.removeWhere((k, _) => !found.contains(k));
      _blanks.removeWhere((k) => !found.contains(k));
    });
  }

  @override
  void dispose() {
    _entry.dispose();
    _source.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(_step == 0 ? 'Ghi lại bài thi' : 'Phân loại lỗi'),
        leading: IconButton(
          icon: const Icon(Icons.close_rounded),
          onPressed: () => _step == 0
              ? Navigator.of(context).maybePop()
              : setState(() => _step = 0),
        ),
      ),
      body: _step == 0 ? _buildEntry() : _buildClassify(),
    );
  }

  // --- step 1: which numbers were wrong ------------------------------------

  Widget _buildEntry() {
    final scheme = Theme.of(context).colorScheme;

    return Column(
      children: [
        Expanded(
          child: ListView(
            padding: const EdgeInsets.all(Metrics.md),
            children: [
              AppCard(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Nguồn đề',
                      style: AppType.label.copyWith(
                        color: scheme.onSurfaceVariant,
                      ),
                    ),
                    const SizedBox(height: Metrics.sm),
                    TextField(
                      controller: _source,
                      style: AppType.body.copyWith(color: scheme.onSurface),
                      decoration: InputDecoration(
                        isDense: true,
                        hintText: 'VD: TOEIC4U · Target 900+ · Test 3',
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(Metrics.radiusSm),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: Metrics.md),
              AppCard(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      'Các câu làm sai',
                      style: AppType.label.copyWith(
                        color: scheme.onSurfaceVariant,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(
                      'Gõ số câu, cách nhau bằng dấu cách hoặc phẩy. '
                      'Nhập khoảng được: 151-155',
                      style: AppType.caption.copyWith(
                        color: scheme.onSurfaceVariant,
                      ),
                    ),
                    const SizedBox(height: Metrics.sm),
                    TextField(
                      controller: _entry,
                      autofocus: true,
                      maxLines: 4,
                      keyboardType: TextInputType.number,
                      onChanged: _parse,
                      style: AppType.numeric(18)
                          .copyWith(color: scheme.onSurface),
                      decoration: InputDecoration(
                        hintText: '7 23 41 58 92 108 131-134 177',
                        border: OutlineInputBorder(
                          borderRadius: BorderRadius.circular(Metrics.radiusSm),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
              if (_numbers.isNotEmpty) ...[
                const SizedBox(height: Metrics.md),
                _PartSummary(numbers: _sorted),
              ],
            ],
          ),
        ),
        SafeArea(
          top: false,
          child: Padding(
            padding: const EdgeInsets.all(Metrics.md),
            child: AppButton(
              label: _numbers.isEmpty
                  ? 'Nhập số câu sai'
                  : 'Phân loại ${_numbers.length} lỗi',
              icon: Icons.arrow_forward_rounded,
              onTap: _numbers.isEmpty
                  ? null
                  : () {
                      FocusScope.of(context).unfocus();
                      setState(() => _step = 1);
                    },
            ),
          ),
        ),
      ],
    );
  }

  // --- step 2: what kind of mistake was each one ---------------------------

  Widget _buildClassify() {
    final scheme = Theme.of(context).colorScheme;
    final done = _classified.length;

    return Column(
      children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(
            Metrics.md,
            0,
            Metrics.md,
            Metrics.sm,
          ),
          child: Row(
            children: [
              Expanded(
                child: Text(
                  'Đã phân loại $done/${_numbers.length}',
                  style: AppType.caption.copyWith(
                    color: scheme.onSurfaceVariant,
                  ),
                ),
              ),
              if (done < _numbers.length)
                Text(
                  'Câu bỏ qua không tính vào điểm yếu',
                  style: AppType.caption.copyWith(
                    color: scheme.onSurfaceVariant,
                  ),
                ),
            ],
          ),
        ),
        Expanded(
          child: ListView.separated(
            padding: const EdgeInsets.fromLTRB(
              Metrics.md,
              0,
              Metrics.md,
              Metrics.xl,
            ),
            itemCount: _sorted.length,
            separatorBuilder: (_, _) => const SizedBox(height: Metrics.sm),
            itemBuilder: (context, i) {
              final number = _sorted[i];
              return _MistakeRow(
                number: number,
                selected: _classified[number],
                isBlank: _blanks.contains(number),
                onPick: (skill) => setState(() {
                  HapticFeedback.selectionClick();
                  _classified[number] = skill;
                }),
                onToggleBlank: () => setState(() {
                  _blanks.contains(number)
                      ? _blanks.remove(number)
                      : _blanks.add(number);
                }),
              );
            },
          ),
        ),
        SafeArea(
          top: false,
          child: Padding(
            padding: const EdgeInsets.all(Metrics.md),
            child: AppButton(
              label: 'Lưu và xem phân tích',
              icon: Icons.insights_rounded,
              tone: ButtonTone.gold,
              onTap: _save,
            ),
          ),
        ),
      ],
    );
  }

  void _save() {
    final test = LoggedTest(
      id: DateTime.now().microsecondsSinceEpoch.toString(),
      sourceName: _source.text.trim(),
      takenAt: DateTime.now(),
      // Correct counts follow from the mistakes: TOEIC is fixed at 100 per
      // section, so the learner never has to type a score.
      listeningRaw: 100 - _sorted.where((n) => n <= 100).length,
      readingRaw: 100 - _sorted.where((n) => n > 100).length,
      mistakes: [
        for (final number in _sorted)
          LoggedMistake(
            questionNumber: number,
            skill: _classified[number],
            wasBlank: _blanks.contains(number),
          ),
      ],
    );
    Navigator.of(context).pop(test);
  }
}

/// Live count per part while the learner types.
///
/// Immediate feedback that the numbers landed where they expected, and often
/// the first useful insight on its own: "12 of my 19 mistakes are Part 7".
class _PartSummary extends StatelessWidget {
  const _PartSummary({required this.numbers});

  final List<int> numbers;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final counts = <Part, int>{};
    for (final number in numbers) {
      final part = LoggedTest.partOf(number);
      counts[part] = (counts[part] ?? 0) + 1;
    }

    return AppCard(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            '${numbers.length} câu sai',
            style: AppType.subtitle.copyWith(color: scheme.onSurface),
          ),
          const SizedBox(height: Metrics.sm),
          Wrap(
            spacing: Metrics.sm,
            runSpacing: Metrics.sm,
            children: [
              for (final part in Part.values)
                if (counts[part] case final count?)
                  StatusChip(
                    label: '${part.label}: $count',
                    colour: Palette.forPart(part.number),
                  ),
            ],
          ),
        ],
      ),
    );
  }
}

/// One mistake, with its part-appropriate skill choices inline.
///
/// Chips rather than a dropdown: five options visible at once is one tap,
/// a dropdown is three. Over twenty mistakes that difference is the whole
/// budget.
class _MistakeRow extends StatelessWidget {
  const _MistakeRow({
    required this.number,
    required this.selected,
    required this.isBlank,
    required this.onPick,
    required this.onToggleBlank,
  });

  final int number;
  final Skill? selected;
  final bool isBlank;
  final ValueChanged<Skill> onPick;
  final VoidCallback onToggleBlank;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final part = LoggedTest.partOf(number);
    final colour = Palette.forPart(part.number);
    final options = LoggedTest.skillsFor(part);

    return AppCard(
      accent: selected == null ? null : colour,
      padding: const EdgeInsets.all(Metrics.md),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 4),
                decoration: BoxDecoration(
                  color: colour.withValues(alpha: 0.14),
                  borderRadius: Metrics.chipRadius,
                ),
                child: Text(
                  'Câu $number',
                  style: AppType.numeric(
                    13,
                    weight: 700,
                  ).copyWith(color: colour),
                ),
              ),
              const SizedBox(width: Metrics.sm),
              Text(
                part.label,
                style: AppType.caption.copyWith(color: scheme.onSurfaceVariant),
              ),
              const Spacer(),
              // A blank is a different diagnosis from a wrong answer, so it
              // is recorded separately rather than folded into the skill.
              GestureDetector(
                onTap: onToggleBlank,
                child: StatusChip(
                  label: 'Bỏ trống',
                  colour: Palette.blank,
                  filled: isBlank,
                  icon: isBlank
                      ? Icons.check_rounded
                      : Icons.radio_button_unchecked_rounded,
                ),
              ),
            ],
          ),
          const SizedBox(height: Metrics.sm),
          Wrap(
            spacing: 6,
            runSpacing: 6,
            children: [
              for (final skill in options)
                GestureDetector(
                  onTap: () => onPick(skill),
                  child: AnimatedContainer(
                    duration: Metrics.fast,
                    padding: const EdgeInsets.symmetric(
                      horizontal: 11,
                      vertical: 7,
                    ),
                    decoration: BoxDecoration(
                      color: selected == skill
                          ? colour
                          : scheme.surfaceContainerHigh,
                      borderRadius: Metrics.chipRadius,
                      border: Border.all(
                        color: selected == skill ? colour : scheme.outline,
                      ),
                    ),
                    child: Text(
                      skill.label,
                      style: AppType.caption.copyWith(
                        color: selected == skill
                            ? Colors.white
                            : scheme.onSurface,
                        fontWeight: selected == skill
                            ? FontWeight.w600
                            : FontWeight.w400,
                      ),
                    ),
                  ),
                ),
            ],
          ),
          if (selected != null) ...[
            const SizedBox(height: Metrics.sm),
            Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Icon(
                  Icons.lightbulb_outline_rounded,
                  size: 15,
                  color: Palette.gold,
                ),
                const SizedBox(width: 6),
                Expanded(
                  child: Text(
                    selected!.hint,
                    style: AppType.caption.copyWith(
                      color: scheme.onSurfaceVariant,
                    ),
                  ),
                ),
              ],
            ),
          ],
        ],
      ),
    );
  }
}
