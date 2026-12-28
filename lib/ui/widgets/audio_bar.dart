import 'package:flutter/material.dart';

import '../../data/speech.dart';
import '../../domain/test_pack.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';

/// Plays, stops and replays the script of one stimulus.
class AudioBar extends StatelessWidget {
  const AudioBar({
    super.key,
    required this.player,
    required this.stimulus,
    this.hint = 'Bấm để nghe',
    this.onPlay,
    this.status,
  });

  final ScriptPlayer player;
  final Stimulus stimulus;

  /// Shown before the first play.
  final String hint;

  /// Replaces plain playing where something has to follow it.
  final VoidCallback? onPlay;

  /// Set where the test decides what plays and when: shown in place of the
  /// controls, which are then switched off.
  final String? status;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return ListenableBuilder(
      listenable: player,
      builder: (context, _) {
        final playing = player.playing == stimulus.id;
        final heard = player.hasHeard(stimulus.id);
        final failed = player.unavailable && heard && !playing;
        return Material(
          color: scheme.surfaceContainerHigh,
          borderRadius: BorderRadius.circular(Metrics.radiusMd),
          clipBehavior: Clip.antiAlias,
          child: InkWell(
            onTap: status != null
                ? null
                : playing
                ? player.stop
                : onPlay ?? () => player.play(stimulus),
            child: Padding(
              padding: const EdgeInsets.all(Metrics.sm),
              child: Row(
                children: [
                  Icon(
                    status != null
                        ? (playing
                              ? Icons.volume_up_rounded
                              : Icons.hourglass_bottom_rounded)
                        : playing
                        ? Icons.stop_circle_rounded
                        : heard
                        ? Icons.replay_circle_filled_rounded
                        : Icons.play_circle_fill_rounded,
                    size: 40,
                    color: scheme.primary,
                  ),
                  const SizedBox(width: Metrics.sm),
                  Expanded(
                    child: Text(
                      failed
                          ? 'Điện thoại thiếu giọng đọc phù hợp. Mở "Nghe thử '
                                'giọng đọc" ở trang chủ để chọn hoặc tải giọng.'
                          : status != null
                          ? status!
                          : playing
                          ? 'Đang phát, bấm để dừng'
                          : heard
                          ? 'Nghe lại'
                          : hint,
                      style: AppType.body.copyWith(
                        color: failed ? Palette.incorrect : scheme.onSurface,
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        );
      },
    );
  }
}
