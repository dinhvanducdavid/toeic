import 'package:flutter/material.dart';

/// The colour system.
///
/// Designed around what this app is for: someone studying at 11pm after work,
/// often for weeks. That pushes three decisions:
///
///  * **dark mode is the primary design**, not an inversion of light. Most
///    sessions happen at night;
///  * the exam surface is deliberately the *quietest* screen in the app —
///    no gradients, no accent colour, nothing competing with the passage;
///  * results and progress are where colour is spent, because that is the
///    screen that has to feel like a reward for 120 minutes of work.
///
/// Correct/incorrect avoid pure red and green: red-green colour blindness is
/// ~8% of men, and this app shows right-versus-wrong on every review screen.
/// The pairing is emerald versus rose, which differ in lightness as well as
/// hue, and every state is also carried by an icon and a label.
abstract final class Palette {
  // --- brand ---------------------------------------------------------------

  /// Indigo. Reads as focus and study without being the generic corporate
  /// blue every other test-prep app uses.
  static const brand = Color(0xFF5B5BD6);
  static const brandBright = Color(0xFF7C7CF0);
  static const brandDim = Color(0xFF3F3FA8);

  /// Reserved for scores and milestones only. Scarcity is what makes it
  /// feel like an achievement rather than decoration.
  static const gold = Color(0xFFF5B544);
  static const goldBright = Color(0xFFFFD27D);

  // --- semantic ------------------------------------------------------------

  static const correct = Color(0xFF2FB880);
  static const correctDim = Color(0xFF1C7A54);
  static const incorrect = Color(0xFFE5547A);
  static const incorrectDim = Color(0xFF9E2F4E);

  /// Left blank. Deliberately not red: a blank is a pacing problem, a
  /// different diagnosis from a wrong answer, and the review screen must
  /// separate them.
  static const blank = Color(0xFF8A8AA3);

  /// Flagged for review during the test.
  static const flag = Color(0xFFE8883C);

  // --- dark surfaces -------------------------------------------------------

  static const darkBase = Color(0xFF0E0E14);
  static const darkSurface = Color(0xFF17171F);
  static const darkSurfaceHigh = Color(0xFF1E1E29);
  static const darkSurfaceHigher = Color(0xFF262633);
  static const darkBorder = Color(0xFF2E2E3C);

  static const darkText = Color(0xFFF2F2F7);
  static const darkTextMuted = Color(0xFF9E9EB3);
  static const darkTextFaint = Color(0xFF6B6B80);

  // --- light surfaces ------------------------------------------------------

  /// Very slightly warm. A pure-white reading surface is fatiguing over a
  /// 75-minute Reading section.
  static const lightBase = Color(0xFFF7F7FB);
  static const lightSurface = Color(0xFFFFFFFF);
  static const lightSurfaceHigh = Color(0xFFF0F0F6);
  static const lightSurfaceHigher = Color(0xFFE7E7F0);
  static const lightBorder = Color(0xFFE2E2EC);

  static const lightText = Color(0xFF14141C);
  static const lightTextMuted = Color(0xFF5C5C72);
  static const lightTextFaint = Color(0xFF8E8EA6);

  /// Colour for a part, used consistently everywhere that part appears so a
  /// learner builds a spatial memory of where their weaknesses live.
  static const partColors = <int, Color>{
    1: Color(0xFF4FA8E8),
    2: Color(0xFF5B8DEF),
    3: Color(0xFF7B6BF0),
    4: Color(0xFF9C5BE0),
    5: Color(0xFFD95B9A),
    6: Color(0xFFE8763C),
    7: Color(0xFFE0A93C),
  };

  static Color forPart(int number) => partColors[number] ?? brand;

  /// Score-band colour, matching how employers actually read TOEIC:
  /// 450 is the common floor, 650 the usual office requirement, 800+ strong.
  static Color forScore(int total) {
    if (total >= 860) return gold;
    if (total >= 730) return correct;
    if (total >= 600) return brandBright;
    if (total >= 450) return flag;
    return blank;
  }

  static String scoreLabel(int total) {
    if (total >= 860) return 'Xuất sắc';
    if (total >= 730) return 'Thành thạo';
    if (total >= 600) return 'Khá';
    if (total >= 450) return 'Trung bình';
    return 'Mới bắt đầu';
  }
}
