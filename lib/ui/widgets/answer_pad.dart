import 'package:flutter/material.dart';

import '../../data/app_store.dart';
import '../theme/app_theme.dart';

/// Floating A/B/C(/D) buttons for answering with one thumb.
///
/// Dragging anywhere on it moves it; tapping the handle turns it between a
/// row and a column. Fills its parent, and lets touches through elsewhere.
class AnswerPad extends StatefulWidget {
  const AnswerPad({
    super.key,
    required this.count,
    required this.chosen,
    required this.onChoose,
    required this.layout,
    required this.onLayout,
  });

  final int count;
  final int? chosen;
  final ValueChanged<int> onChoose;
  final PadLayout layout;

  /// Called when a move or turn is finished, not on every frame of it.
  final ValueChanged<PadLayout> onLayout;

  static const button = 54.0;
  static const _handle = 32.0;
  static const _inset = 5.0;
  static const thickness = button + _inset * 2;

  @override
  State<AnswerPad> createState() => _AnswerPadState();
}

class _AnswerPadState extends State<AnswerPad> {
  /// Position while a finger is moving it, as a share of the free space.
  Offset? _dragged;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final layout = widget.layout;
    final length =
        AnswerPad._handle +
        AnswerPad.button * widget.count +
        AnswerPad._inset * 2;
    final size = layout.vertical
        ? Size(AnswerPad.thickness, length)
        : Size(length, AnswerPad.thickness);

    // The margin keeps it clear of the edge where a swipe means "back".
    return Padding(
      padding: const EdgeInsets.all(Metrics.sm),
      child: LayoutBuilder(
        builder: (context, constraints) {
          final freeX = (constraints.maxWidth - size.width).clamp(
            1.0,
            double.infinity,
          );
          final freeY = (constraints.maxHeight - size.height).clamp(
            1.0,
            double.infinity,
          );
          final at = _dragged ?? Offset(layout.x, layout.y);

          return Stack(
            children: [
              Positioned(
                left: at.dx * freeX,
                top: at.dy * freeY,
                width: size.width,
                height: size.height,
                child: GestureDetector(
                  onPanUpdate: (details) => setState(() {
                    final from = _dragged ?? at;
                    _dragged = Offset(
                      (from.dx + details.delta.dx / freeX).clamp(0.0, 1.0),
                      (from.dy + details.delta.dy / freeY).clamp(0.0, 1.0),
                    );
                  }),
                  onPanEnd: (_) => _settle(),
                  onPanCancel: _settle,
                  child: Material(
                    color: scheme.surfaceContainerHighest.withValues(
                      alpha: 0.94,
                    ),
                    elevation: 6,
                    shape: StadiumBorder(
                      side: BorderSide(color: scheme.outline),
                    ),
                    clipBehavior: Clip.antiAlias,
                    child: Padding(
                      padding: const EdgeInsets.all(AnswerPad._inset),
                      child: Flex(
                        direction: layout.vertical
                            ? Axis.vertical
                            : Axis.horizontal,
                        children: [
                          _handle(scheme),
                          for (var i = 0; i < widget.count; i++)
                            _letter(scheme, i),
                        ],
                      ),
                    ),
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }

  void _settle() {
    final at = _dragged;
    if (at == null) return;
    final layout = widget.layout;
    widget.onLayout((
      x: at.dx,
      y: at.dy,
      vertical: layout.vertical,
      visible: layout.visible,
    ));
    setState(() => _dragged = null);
  }

  Widget _handle(ColorScheme scheme) {
    final layout = widget.layout;
    return Semantics(
      button: true,
      label: 'Xoay thanh đáp án',
      child: InkWell(
        customBorder: const StadiumBorder(),
        onTap: () => widget.onLayout((
          x: layout.x,
          y: layout.y,
          vertical: !layout.vertical,
          visible: layout.visible,
        )),
        child: SizedBox(
          width: layout.vertical ? AnswerPad.button : AnswerPad._handle,
          height: layout.vertical ? AnswerPad._handle : AnswerPad.button,
          child: Icon(
            layout.vertical
                ? Icons.drag_handle_rounded
                : Icons.drag_indicator_rounded,
            size: 20,
            color: scheme.onSurfaceVariant,
          ),
        ),
      ),
    );
  }

  Widget _letter(ColorScheme scheme, int i) {
    final letter = String.fromCharCode(65 + i);
    final selected = widget.chosen == i;
    return Semantics(
      button: true,
      selected: selected,
      label: 'Chọn $letter',
      excludeSemantics: true,
      onTap: () => widget.onChoose(i),
      child: InkWell(
        key: ValueKey('pad-$letter'),
        customBorder: const CircleBorder(),
        onTap: () => widget.onChoose(i),
        child: SizedBox.square(
          dimension: AnswerPad.button,
          child: Center(
            child: AnimatedContainer(
              duration: Metrics.fast,
              width: 44,
              height: 44,
              alignment: Alignment.center,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: selected ? scheme.primary : scheme.surface,
                border: Border.all(
                  color: selected ? scheme.primary : scheme.outline,
                ),
              ),
              child: Text(
                letter,
                style: AppType.subtitle.copyWith(
                  color: selected ? Colors.white : scheme.onSurface,
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
