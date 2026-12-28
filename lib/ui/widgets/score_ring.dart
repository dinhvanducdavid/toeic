import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../theme/app_theme.dart';
import '../theme/palette.dart';

/// The score, as the hero of the results screen.
///
/// Counts up rather than appearing. 120 minutes of work deserves a beat of
/// anticipation, and a number that animates is read more carefully than one
/// that is simply there.
///
/// The arc is capped at 990 and starts at the bottom, so the gap at the
/// bottom reads as "distance still to go" rather than as a broken circle.
class ScoreRing extends StatefulWidget {
  const ScoreRing({
    super.key,
    required this.score,
    this.size = 240,
    this.maxScore = 990,
    this.label,
    this.animate = true,
  });

  final int score;
  final double size;
  final int maxScore;
  final String? label;
  final bool animate;

  @override
  State<ScoreRing> createState() => _ScoreRingState();
}

class _ScoreRingState extends State<ScoreRing>
    with SingleTickerProviderStateMixin {
  late final AnimationController _controller;

  @override
  void initState() {
    super.initState();
    _controller = AnimationController(
      vsync: this,
      duration: const Duration(milliseconds: 1400),
    );
    if (widget.animate) {
      _controller.forward();
    } else {
      _controller.value = 1;
    }
  }

  @override
  void didUpdateWidget(ScoreRing old) {
    super.didUpdateWidget(old);
    if (old.score != widget.score && widget.animate) {
      _controller.forward(from: 0);
    }
  }

  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final colour = Palette.forScore(widget.score);

    return AnimatedBuilder(
      animation: _controller,
      builder: (context, _) {
        // Decelerating count: fast at first, lingering on the last few
        // points, which is where the learner's attention is.
        final t = Curves.easeOutQuart.transform(_controller.value);
        final shown = (widget.score * t).round();

        return SizedBox(
          width: widget.size,
          height: widget.size,
          child: Stack(
            alignment: Alignment.center,
            children: [
              CustomPaint(
                size: Size.square(widget.size),
                painter: _RingPainter(
                  progress: t * widget.score / widget.maxScore,
                  colour: colour,
                  track: scheme.surfaceContainerHighest,
                ),
              ),
              Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(
                    '$shown',
                    style: AppType.scoreHero.copyWith(color: scheme.onSurface),
                  ),
                  const SizedBox(height: Metrics.xs),
                  Text(
                    widget.label ?? Palette.scoreLabel(widget.score),
                    style: AppType.label.copyWith(color: colour),
                  ),
                ],
              ),
            ],
          ),
        );
      },
    );
  }
}

class _RingPainter extends CustomPainter {
  _RingPainter({
    required this.progress,
    required this.colour,
    required this.track,
  });

  final double progress;
  final Color colour;
  final Color track;

  /// Leaves a gap at the bottom so the ring reads as a gauge.
  static const _gap = math.pi * 0.42;

  @override
  void paint(Canvas canvas, Size size) {
    const stroke = 16.0;
    final rect = Rect.fromLTWH(
      stroke / 2,
      stroke / 2,
      size.width - stroke,
      size.height - stroke,
    );
    final start = math.pi / 2 + _gap / 2;
    final sweep = math.pi * 2 - _gap;

    canvas.drawArc(
      rect,
      start,
      sweep,
      false,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = stroke
        ..strokeCap = StrokeCap.round
        ..color = track,
    );

    if (progress <= 0) return;

    canvas.drawArc(
      rect,
      start,
      sweep * progress.clamp(0.0, 1.0),
      false,
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = stroke
        ..strokeCap = StrokeCap.round
        // Sweeping the gradient along the arc makes the far end brighter,
        // which reads as momentum rather than as a flat measurement.
        ..shader = SweepGradient(
          startAngle: start,
          endAngle: start + sweep,
          colors: [colour.withValues(alpha: 0.55), colour],
        ).createShader(rect),
    );
  }

  @override
  bool shouldRepaint(_RingPainter old) =>
      old.progress != progress || old.colour != colour;
}
