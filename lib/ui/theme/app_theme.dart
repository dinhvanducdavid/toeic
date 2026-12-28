import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import 'palette.dart';

/// Typography and theme.
///
/// Two faces, each doing a job the other cannot:
///
///  * **Plus Jakarta Sans** for interface and display. Distinctive enough to
///    give the app a face of its own rather than looking like stock Material.
///  * **Inter** for reading passages and long questions. It was drawn for
///    screen text at small sizes, and this is a *reading comprehension* test —
///    if the passage is tiring to read, the app is making the exam harder
///    than the real one.
///
/// Both are variable fonts, so weight comes from [FontVariation] on the
/// `wght` axis.
abstract final class AppType {
  static const display = 'JakartaSans';
  static const text = 'Inter';

  static TextStyle _jakarta(
    double size,
    double weight, {
    double? height,
    double? spacing,
  }) {
    return TextStyle(
      fontFamily: display,
      fontSize: size,
      height: height,
      letterSpacing: spacing,
      fontVariations: [FontVariation('wght', weight)],
      fontWeight: _nearest(weight),
    );
  }

  static TextStyle _inter(double size, double weight, {double? height}) {
    return TextStyle(
      fontFamily: text,
      fontSize: size,
      height: height,
      fontVariations: [FontVariation('wght', weight)],
      fontWeight: _nearest(weight),
    );
  }

  static FontWeight _nearest(double weight) =>
      FontWeight.values[((weight / 100).round().clamp(1, 9)) - 1];

  /// The score on the results screen. Tight tracking at this size stops a
  /// four-digit number sprawling.
  static TextStyle get scoreHero =>
      _jakarta(72, 800, height: 1.0, spacing: -2.5);

  static TextStyle get scoreLarge =>
      _jakarta(40, 800, height: 1.05, spacing: -1.2);

  static TextStyle get titleLarge =>
      _jakarta(28, 700, height: 1.2, spacing: -0.6);
  static TextStyle get title => _jakarta(22, 700, height: 1.25, spacing: -0.3);
  static TextStyle get subtitle => _jakarta(17, 600, height: 1.3);
  static TextStyle get label => _jakarta(14, 600, height: 1.3);

  /// All-caps section markers. Needs positive tracking or it turns to mush.
  static TextStyle get overline => _jakarta(11, 700, spacing: 1.3);

  /// Reading passages. 1.65 line height and 17px is the comfortable end of
  /// the range for sustained reading on a phone.
  static TextStyle get passage => _inter(17, 400, height: 1.65);
  static TextStyle get body => _inter(15, 400, height: 1.55);
  static TextStyle get bodyStrong => _inter(15, 600, height: 1.5);
  static TextStyle get caption => _inter(13, 400, height: 1.4);

  /// Answer options. Slightly larger than body: they are tap targets and
  /// get read repeatedly under time pressure.
  static TextStyle get choice => _inter(16, 450, height: 1.45);

  /// Question numbers, timers, counts. Tabular figures stop the clock from
  /// jittering as digits change.
  static TextStyle numeric(double size, {double weight = 600}) => TextStyle(
    fontFamily: display,
    fontSize: size,
    fontVariations: [FontVariation('wght', weight)],
    fontWeight: _nearest(weight),
    fontFeatures: const [FontFeature.tabularFigures()],
    letterSpacing: -0.2,
  );
}

/// Spacing, radii and motion.
abstract final class Metrics {
  static const xs = 4.0;
  static const sm = 8.0;
  static const md = 16.0;
  static const lg = 24.0;
  static const xl = 32.0;
  static const xxl = 48.0;

  static const radiusSm = 10.0;
  static const radiusMd = 16.0;
  static const radiusLg = 24.0;
  static const radiusXl = 32.0;

  static const cardRadius = BorderRadius.all(Radius.circular(radiusLg));
  static const chipRadius = BorderRadius.all(Radius.circular(radiusSm));

  /// Tap targets. 56 rather than Material's 48: answer options are hit
  /// repeatedly at speed and a mis-tap costs a point.
  static const touchTarget = 56.0;

  // Motion. Short and springy — a study app is used in short bursts, and
  // slow transitions become irritating by the hundredth question.
  static const fast = Duration(milliseconds: 150);
  static const normal = Duration(milliseconds: 260);
  static const slow = Duration(milliseconds: 420);
  static const celebrate = Duration(milliseconds: 900);

  static const easeOut = Curves.easeOutCubic;
  static const spring = Curves.easeOutBack;
  static const emphasised = Cubic(0.2, 0, 0, 1);
}

abstract final class AppTheme {
  static ThemeData dark() => _build(Brightness.dark);
  static ThemeData light() => _build(Brightness.light);

  static ThemeData _build(Brightness brightness) {
    final isDark = brightness == Brightness.dark;

    final scheme = ColorScheme(
      brightness: brightness,
      primary: isDark ? Palette.brandBright : Palette.brand,
      onPrimary: Colors.white,
      primaryContainer: isDark ? Palette.brandDim : const Color(0xFFE4E4FB),
      onPrimaryContainer: isDark ? Colors.white : Palette.brandDim,
      secondary: Palette.gold,
      onSecondary: const Color(0xFF2A1E00),
      error: Palette.incorrect,
      onError: Colors.white,
      surface: isDark ? Palette.darkSurface : Palette.lightSurface,
      onSurface: isDark ? Palette.darkText : Palette.lightText,
      surfaceContainerLowest: isDark ? Palette.darkBase : Palette.lightBase,
      surfaceContainerHigh: isDark
          ? Palette.darkSurfaceHigh
          : Palette.lightSurfaceHigh,
      surfaceContainerHighest: isDark
          ? Palette.darkSurfaceHigher
          : Palette.lightSurfaceHigher,
      onSurfaceVariant: isDark ? Palette.darkTextMuted : Palette.lightTextMuted,
      outline: isDark ? Palette.darkBorder : Palette.lightBorder,
    );

    final base = ThemeData(
      useMaterial3: true,
      colorScheme: scheme,
      fontFamily: AppType.text,
    );

    return base.copyWith(
      scaffoldBackgroundColor: isDark ? Palette.darkBase : Palette.lightBase,
      splashFactory: InkSparkle.splashFactory,
      textTheme: base.textTheme.apply(
        fontFamily: AppType.text,
        bodyColor: scheme.onSurface,
        displayColor: scheme.onSurface,
      ),
      appBarTheme: AppBarTheme(
        backgroundColor: Colors.transparent,
        surfaceTintColor: Colors.transparent,
        elevation: 0,
        scrolledUnderElevation: 0,
        centerTitle: false,
        titleTextStyle: AppType.title.copyWith(color: scheme.onSurface),
        systemOverlayStyle: isDark
            ? SystemUiOverlayStyle.light.copyWith(
                statusBarColor: Colors.transparent,
                systemNavigationBarColor: Colors.transparent,
              )
            : SystemUiOverlayStyle.dark.copyWith(
                statusBarColor: Colors.transparent,
                systemNavigationBarColor: Colors.transparent,
              ),
      ),
      dividerTheme: DividerThemeData(
        color: scheme.outline,
        thickness: 1,
        space: 1,
      ),
      pageTransitionsTheme: const PageTransitionsTheme(
        builders: {
          TargetPlatform.android: _FadeThroughTransitions(),
          TargetPlatform.iOS: _FadeThroughTransitions(),
        },
      ),
    );
  }
}

/// Fade-through rather than a slide.
///
/// Screens in this app are peers — dashboard, test, results — not a
/// hierarchy, and a horizontal slide implies a drill-down that is not there.
/// The slight upward lift gives direction without implying depth.
class _FadeThroughTransitions extends PageTransitionsBuilder {
  const _FadeThroughTransitions();

  @override
  Widget buildTransitions<T>(
    PageRoute<T> route,
    BuildContext context,
    Animation<double> animation,
    Animation<double> secondaryAnimation,
    Widget child,
  ) {
    final curved = CurvedAnimation(
      parent: animation,
      curve: Metrics.emphasised,
      reverseCurve: Metrics.easeOut,
    );
    return FadeTransition(
      opacity: curved,
      child: SlideTransition(
        position: Tween(
          begin: const Offset(0, 0.02),
          end: Offset.zero,
        ).animate(curved),
        child: child,
      ),
    );
  }

  @override
  Duration get transitionDuration => Metrics.normal;
}
