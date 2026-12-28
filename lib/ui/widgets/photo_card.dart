import 'package:flutter/material.dart';

import '../theme/app_theme.dart';

/// The photograph of a Part 1 question.
class PhotoCard extends StatelessWidget {
  const PhotoCard({super.key, required this.path});

  final String path;

  @override
  Widget build(BuildContext context) => ClipRRect(
    borderRadius: BorderRadius.circular(Metrics.radiusMd),
    child: Image.asset(
      path,
      fit: BoxFit.fitWidth,
      semanticLabel: 'Ảnh của câu hỏi',
    ),
  );
}
