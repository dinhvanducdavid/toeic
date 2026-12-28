import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../theme/app_theme.dart';
import '../theme/palette.dart';

/// The shared component kit.
///
/// Everything here answers to one rule: the exam screen must stay calm, and
/// every other screen may be expressive. Components therefore take their
/// emphasis from the caller rather than deciding for themselves.

/// A surface card. Flat with a hairline border rather than a drop shadow —
/// shadows on a dark background read as smudges, and this app is dark-first.
class AppCard extends StatelessWidget {
  const AppCard({
    super.key,
    required this.child,
    this.padding = const EdgeInsets.all(Metrics.md),
    this.onTap,
    this.accent,
    this.elevated = false,
  });

  final Widget child;
  final EdgeInsets padding;
  final VoidCallback? onTap;

  /// Tints the border and adds a left edge, used to carry a part's colour.
  final Color? accent;

  final bool elevated;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final surface = elevated ? scheme.surfaceContainerHigh : scheme.surface;

    final content = Container(
      padding: padding,
      decoration: BoxDecoration(
        color: surface,
        borderRadius: Metrics.cardRadius,
        border: Border.all(
          color: accent?.withValues(alpha: 0.35) ?? scheme.outline,
          width: 1,
        ),
      ),
      child: child,
    );

    if (onTap == null) return content;
    return _Pressable(onTap: onTap!, child: content);
  }
}

/// Scale-on-press wrapper with haptics.
///
/// Used everywhere instead of ink splashes: a splash is hard to see on a
/// dark surface, and a physical squash is readable at a glance under time
/// pressure.
class _Pressable extends StatefulWidget {
  const _Pressable({
    required this.onTap,
    required this.child,
    this.scale = 0.97,
  });

  final VoidCallback onTap;
  final Widget child;
  final double scale;

  @override
  State<_Pressable> createState() => _PressableState();
}

class _PressableState extends State<_Pressable> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTapDown: (_) => setState(() => _down = true),
      onTapUp: (_) => setState(() => _down = false),
      onTapCancel: () => setState(() => _down = false),
      onTap: () {
        HapticFeedback.lightImpact();
        widget.onTap();
      },
      child: AnimatedScale(
        scale: _down ? widget.scale : 1,
        duration: Metrics.fast,
        curve: Metrics.easeOut,
        child: widget.child,
      ),
    );
  }
}

/// Primary action.
class AppButton extends StatelessWidget {
  const AppButton({
    super.key,
    required this.label,
    required this.onTap,
    this.icon,
    this.tone = ButtonTone.primary,
    this.expand = true,
  });

  final String label;
  final VoidCallback? onTap;
  final IconData? icon;
  final ButtonTone tone;
  final bool expand;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final (background, foreground, border) = switch (tone) {
      ButtonTone.primary => (scheme.primary, Colors.white, null),
      ButtonTone.gold => (Palette.gold, const Color(0xFF2A1E00), null),
      ButtonTone.neutral => (
        scheme.surfaceContainerHigh,
        scheme.onSurface,
        scheme.outline,
      ),
      ButtonTone.quiet => (
        Colors.transparent,
        scheme.onSurfaceVariant,
        scheme.outline,
      ),
    };

    final content = Container(
      height: Metrics.touchTarget,
      padding: const EdgeInsets.symmetric(horizontal: Metrics.lg),
      decoration: BoxDecoration(
        color: onTap == null ? scheme.surfaceContainerHigh : background,
        borderRadius: BorderRadius.circular(Metrics.radiusMd),
        border: border == null ? null : Border.all(color: border),
      ),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.center,
        mainAxisSize: expand ? MainAxisSize.max : MainAxisSize.min,
        children: [
          if (icon != null) ...[
            Icon(
              icon,
              size: 20,
              color: onTap == null ? scheme.onSurfaceVariant : foreground,
            ),
            const SizedBox(width: Metrics.sm),
          ],
          Flexible(
            child: Text(
              label,
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
              style: AppType.subtitle.copyWith(
                color: onTap == null ? scheme.onSurfaceVariant : foreground,
              ),
            ),
          ),
        ],
      ),
    );

    if (onTap == null) return content;
    return _Pressable(onTap: onTap!, scale: 0.98, child: content);
  }
}

enum ButtonTone { primary, gold, neutral, quiet }

/// Small status pill.
class StatusChip extends StatelessWidget {
  const StatusChip({
    super.key,
    required this.label,
    this.colour,
    this.icon,
    this.filled = false,
  });

  final String label;
  final Color? colour;
  final IconData? icon;
  final bool filled;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final tint = colour ?? scheme.onSurfaceVariant;

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
      decoration: BoxDecoration(
        color: filled ? tint : tint.withValues(alpha: 0.12),
        borderRadius: Metrics.chipRadius,
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          if (icon != null) ...[
            Icon(icon, size: 13, color: filled ? Colors.white : tint),
            const SizedBox(width: 5),
          ],
          Text(
            label,
            style: AppType.caption.copyWith(
              color: filled ? Colors.white : tint,
              fontWeight: FontWeight.w600,
            ),
          ),
        ],
      ),
    );
  }
}

/// A labelled horizontal bar, used for per-skill and per-part accuracy.
///
/// Shows the count as well as the proportion: "18/30" tells a learner how
/// much evidence the percentage rests on, which a bare bar does not.
class StatBar extends StatelessWidget {
  const StatBar({
    super.key,
    required this.label,
    required this.correct,
    required this.total,
    this.colour,
    this.trailing,
  });

  final String label;
  final int correct;
  final int total;
  final Color? colour;
  final String? trailing;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final fraction = total == 0 ? 0.0 : correct / total;
    final tint =
        colour ??
        (fraction >= 0.8
            ? Palette.correct
            : fraction >= 0.6
            ? Palette.brandBright
            : Palette.incorrect);

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          children: [
            Expanded(
              child: Text(
                label,
                maxLines: 1,
                overflow: TextOverflow.ellipsis,
                style: AppType.body.copyWith(color: scheme.onSurface),
              ),
            ),
            const SizedBox(width: Metrics.sm),
            Text(
              trailing ?? '$correct/$total',
              style: AppType.numeric(
                13,
                weight: 600,
              ).copyWith(color: scheme.onSurfaceVariant),
            ),
          ],
        ),
        const SizedBox(height: 6),
        ClipRRect(
          borderRadius: BorderRadius.circular(4),
          child: TweenAnimationBuilder<double>(
            tween: Tween(begin: 0, end: fraction),
            duration: Metrics.slow,
            curve: Metrics.easeOut,
            builder: (context, value, _) => LinearProgressIndicator(
              value: value,
              minHeight: 7,
              backgroundColor: scheme.surfaceContainerHighest,
              valueColor: AlwaysStoppedAnimation(tint),
            ),
          ),
        ),
      ],
    );
  }
}

/// Fades and lifts children in sequence.
///
/// Used on the results screen so the eye is led down the page in the order
/// the information should be read, rather than being hit with all of it.
class Stagger extends StatelessWidget {
  const Stagger({
    super.key,
    required this.index,
    required this.child,
    this.step = const Duration(milliseconds: 70),
  });

  final int index;
  final Widget child;
  final Duration step;

  @override
  Widget build(BuildContext context) {
    return TweenAnimationBuilder<double>(
      tween: Tween(begin: 0, end: 1),
      duration: Metrics.slow + step * index,
      curve: Interval(
        // Each item waits its turn, then runs the same curve.
        (index * 0.08).clamp(0.0, 0.7),
        1,
        curve: Metrics.emphasised,
      ),
      builder: (context, t, child) => Opacity(
        opacity: t,
        child: Transform.translate(
          offset: Offset(0, 16 * (1 - t)),
          child: child,
        ),
      ),
      child: child,
    );
  }
}

/// Section heading used across screens.
class SectionTitle extends StatelessWidget {
  const SectionTitle(this.text, {super.key, this.action, this.onAction});

  final String text;
  final String? action;
  final VoidCallback? onAction;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Padding(
      padding: const EdgeInsets.only(bottom: Metrics.sm, top: Metrics.lg),
      child: Row(
        children: [
          Expanded(
            child: Text(
              text,
              style: AppType.title.copyWith(color: scheme.onSurface),
            ),
          ),
          if (action != null)
            GestureDetector(
              onTap: onAction,
              child: Text(
                action!,
                style: AppType.label.copyWith(color: scheme.primary),
              ),
            ),
        ],
      ),
    );
  }
}
