import 'package:flutter/foundation.dart';

import 'skill.dart';

/// A voice for one speaker in a listening script.
///
/// TOEIC deliberately mixes four accents, and a learner who has only ever
/// heard American English loses points to the Australian speaker rather than
/// to the question. Packs therefore specify an accent per speaker and the app
/// asks the device for the closest voice it has.
@immutable
class VoiceSpec {
  const VoiceSpec({required this.locale, required this.female});

  /// BCP-47 tag: en-US, en-GB, en-AU, en-CA.
  final String locale;
  final bool female;

  String get accentLabel => switch (locale) {
    'en-US' => 'Mỹ',
    'en-GB' => 'Anh',
    'en-AU' => 'Úc',
    'en-CA' => 'Canada',
    _ => locale,
  };

  factory VoiceSpec.fromJson(Map<String, dynamic> json) => VoiceSpec(
    locale: json['locale'] as String? ?? 'en-US',
    female: json['female'] as bool? ?? true,
  );

  Map<String, dynamic> toJson() => {'locale': locale, 'female': female};
}

/// One spoken line.
@immutable
class ScriptLine {
  const ScriptLine({
    required this.speakerId,
    required this.text,
    this.pauseAfterMs = 0,
    this.isChoice = false,
    this.choiceIndex,
  });

  final String speakerId;
  final String text;

  /// Silence after this line. Carries the pacing of the real test: five
  /// seconds between Part 1 items, eight after a Part 3 question.
  final int pauseAfterMs;

  /// True for the spoken A/B/C(/D) options in Parts 1 and 2, which are heard
  /// but never printed. Marking them lets the review screen show them as
  /// labelled options while the exam screen keeps them hidden.
  final bool isChoice;

  /// 0-based option this line is, when [isChoice].
  final int? choiceIndex;

  factory ScriptLine.fromJson(Map<String, dynamic> json) => ScriptLine(
    speakerId: json['speaker'] as String,
    text: json['text'] as String,
    pauseAfterMs: (json['pauseAfterMs'] as num?)?.toInt() ?? 0,
    isChoice: json['isChoice'] as bool? ?? false,
    choiceIndex: (json['choiceIndex'] as num?)?.toInt(),
  );

  Map<String, dynamic> toJson() => {
    'speaker': speakerId,
    'text': text,
    if (pauseAfterMs > 0) 'pauseAfterMs': pauseAfterMs,
    if (isChoice) 'isChoice': true,
    if (choiceIndex != null) 'choiceIndex': choiceIndex,
  };
}

/// Everything several questions can share: a photo, an audio script, one or
/// more reading passages.
///
/// Modelled as one type rather than a hierarchy because a single Part 3 item
/// can have *all three* — a conversation, plus a schedule graphic the learner
/// must cross-reference.
@immutable
class Stimulus {
  const Stimulus({
    required this.id,
    this.speakers = const {},
    this.script = const [],
    this.passages = const [],
    this.imagePath,
    this.audioPath,
  });

  final String id;

  /// speakerId -> voice. Keys are referenced by [ScriptLine.speakerId].
  final Map<String, VoiceSpec> speakers;

  /// The audio, as text. This *is* the transcript, which is why the review
  /// screen can highlight the line containing the answer with no extra
  /// authoring work and no timing alignment.
  final List<ScriptLine> script;

  /// Reading passages. More than one means Part 7 multiple-passage, where
  /// the answer requires combining them.
  final List<Passage> passages;

  /// Photo for Part 1, or a chart/schedule/map for a graphic question.
  final String? imagePath;

  /// Optional pre-recorded audio.
  ///
  /// When present the app plays this instead of synthesising [script], so a
  /// pack can be upgraded to real voice recordings later without any code
  /// change — the same fallback contract the rest of the app uses.
  final String? audioPath;

  bool get hasAudio => script.isNotEmpty || audioPath != null;

  /// Full transcript text, for the review screen and for mining vocabulary
  /// out of questions the learner got wrong.
  String get transcript => script.map((line) => line.text).join('\n');

  factory Stimulus.fromJson(Map<String, dynamic> json) => Stimulus(
    id: json['id'] as String,
    speakers: {
      for (final entry in (json['speakers'] as Map? ?? {}).entries)
        entry.key as String: VoiceSpec.fromJson(
          (entry.value as Map).cast<String, dynamic>(),
        ),
    },
    script: ((json['script'] as List?) ?? [])
        .cast<Map<String, dynamic>>()
        .map(ScriptLine.fromJson)
        .toList(growable: false),
    passages: ((json['passages'] as List?) ?? [])
        .cast<Map<String, dynamic>>()
        .map(Passage.fromJson)
        .toList(growable: false),
    imagePath: json['image'] as String?,
    audioPath: json['audio'] as String?,
  );
}

/// One reading text, with the label TOEIC prints above it.
@immutable
class Passage {
  const Passage({required this.kind, required this.body, this.heading});

  /// "email", "notice", "article", "text message chain"… Shown to the
  /// learner because the genre is itself a clue to where answers live.
  final String kind;

  /// Body text. `[1]` … `[4]` mark sentence-insertion slots; `___(131)___`
  /// marks a Part 6 blank.
  final String body;

  final String? heading;

  factory Passage.fromJson(Map<String, dynamic> json) => Passage(
    kind: json['kind'] as String? ?? 'text',
    body: json['body'] as String,
    heading: json['heading'] as String?,
  );
}

/// One question.
@immutable
class Question {
  const Question({
    required this.number,
    required this.part,
    required this.skill,
    required this.correctIndex,
    this.prompt = '',
    this.choices = const [],
    this.explanation = '',
    this.stimulusId,
  });

  /// 1–200, matching the answer sheet the learner would fill in.
  final int number;

  final Part part;
  final Skill skill;

  /// 0-based index into [choices], or into the spoken options for Parts 1-2.
  final int correctIndex;

  /// The printed question. Empty for Parts 1 and 2, where nothing is printed
  /// at all — the learner only ever hears it.
  final String prompt;

  /// Printed options. Empty for Parts 1 and 2 for the same reason.
  final List<String> choices;

  /// Why the answer is right, and ideally why the tempting wrong one is
  /// wrong. A learner reviewing a mistake needs the trap named.
  final String explanation;

  final String? stimulusId;

  /// Parts 1 and 2 print nothing, so the UI shows bare option bubbles.
  bool get isPrinted => choices.isNotEmpty;

  /// Part 2 offers three options; everything else offers four.
  int get choiceCount =>
      choices.isNotEmpty ? choices.length : (part == Part.part2 ? 3 : 4);

  String get correctLabel => String.fromCharCode(65 + correctIndex);

  factory Question.fromJson(Map<String, dynamic> json) {
    final skillName = json['skill'] as String;
    final skill = Skill.byName(skillName);
    if (skill == null) throw FormatException('Unknown skill: $skillName');
    return Question(
      number: (json['number'] as num).toInt(),
      part: Part.fromNumber((json['part'] as num).toInt()),
      skill: skill,
      correctIndex: (json['correct'] as num).toInt(),
      prompt: json['prompt'] as String? ?? '',
      choices: ((json['choices'] as List?) ?? const []).cast<String>().toList(
        growable: false,
      ),
      explanation: json['explanation'] as String? ?? '',
      stimulusId: json['stimulus'] as String?,
    );
  }
}

/// A complete practice test.
@immutable
class TestPack {
  const TestPack({
    required this.id,
    required this.title,
    required this.questions,
    required this.stimuli,
    this.author = '',
    this.notes = '',
    this.paced = false,
  });

  /// Sat as in the real test: every recording plays once, the test moves on
  /// by itself, and there is no way back into Listening.
  final bool paced;

  final String id;
  final String title;
  final List<Question> questions;
  final Map<String, Stimulus> stimuli;

  /// Who wrote this pack. Original content the app owns says so here, which
  /// is also what lets a user-imported pack be labelled as theirs.
  final String author;

  final String notes;

  Stimulus? stimulusFor(Question question) =>
      question.stimulusId == null ? null : stimuli[question.stimulusId];

  List<Question> inPart(Part part) =>
      questions.where((q) => q.part == part).toList(growable: false);

  List<Question> inSection(Section section) =>
      questions.where((q) => q.part.section == section).toList(growable: false);

  /// Questions sharing a stimulus, in order — the set a learner sees on one
  /// screen.
  List<Question> inSet(String stimulusId) =>
      questions.where((q) => q.stimulusId == stimulusId).toList(growable: false)
        ..sort((a, b) => a.number.compareTo(b.number));

  bool get isComplete => questions.length == 200;

  /// Whether it holds as many questions of every part as the real section.
  bool isFull(Section section) => Part.values
      .where((part) => part.section == section)
      .every((part) => inPart(part).length == part.questionCount);

  bool get hasListening => questions.any((q) => q.part.isListening);

  /// Time allowed for the Reading questions, or null where only the audio
  /// sets the pace. A full Reading section gets the official 75 minutes;
  /// anything shorter gets about 20 seconds per Part 5 question, 30 for
  /// Part 6 and 65 for Part 7.
  Duration? get allowance {
    if (hasListening && !paced) return null;
    final reading = inSection(Section.reading);
    if (reading.isEmpty) return null;
    if (isFull(Section.reading)) return const Duration(minutes: 75);
    return reading.fold<Duration>(
      Duration.zero,
      (sum, q) =>
          sum +
          Duration(
            seconds: switch (q.part) {
              Part.part6 => 30,
              Part.part7 => 65,
              _ => 20,
            },
          ),
    );
  }

  /// The question as asked, whether printed or only spoken.
  String promptOf(Question question) {
    if (question.prompt.isNotEmpty) return question.prompt;
    final script = stimulusFor(question)?.script ?? const [];
    return script.where((l) => !l.isChoice).map((l) => l.text).join(' ');
  }

  /// The options as given, whether printed or only spoken.
  List<String> choicesOf(Question question) {
    if (question.isPrinted) return question.choices;
    final script = stimulusFor(question)?.script ?? const [];
    return [
      for (final line in script)
        if (line.isChoice) line.text,
    ];
  }

  /// Problems that would hurt a learner, in a form a pack author can fix.
  ///
  /// Run before a pack is ever offered: a pack with a missing stimulus or a
  /// mis-numbered question wastes someone's 120 minutes.
  ///
  /// [fullTest] also demands the official 200-question layout; drills and
  /// imported packs pass false. Explanations are only required of packs this
  /// app ships.
  List<String> validate({bool fullTest = true, bool needExplanations = true}) {
    final problems = <String>[];
    final seen = <int>{};

    for (final question in questions) {
      if (!seen.add(question.number)) {
        problems.add('Câu ${question.number}: số thứ tự bị trùng');
      }
      if (question.number < 1 || question.number > 200) {
        problems.add('Câu ${question.number}: ngoài khoảng 1–200');
      }
      if (question.correctIndex < 0 ||
          question.correctIndex >= question.choiceCount) {
        problems.add(
          'Câu ${question.number}: đáp án ${question.correctIndex} '
          'ngoài ${question.choiceCount} lựa chọn',
        );
      }
      if (question.stimulusId != null &&
          !stimuli.containsKey(question.stimulusId)) {
        problems.add(
          'Câu ${question.number}: thiếu ngữ liệu "${question.stimulusId}"',
        );
      }
      if (question.part.isListening &&
          !(stimuli[question.stimulusId]?.hasAudio ?? false)) {
        problems.add('Câu ${question.number}: ngữ liệu nghe không có audio');
      }
      if (needExplanations && question.explanation.isEmpty) {
        problems.add('Câu ${question.number}: chưa có giải thích');
      }
      final spoken = choicesOf(question).length;
      if (!question.isPrinted && spoken != question.choiceCount) {
        problems.add(
          'Câu ${question.number}: có $spoken lựa chọn được đọc, '
          'cần ${question.choiceCount}',
        );
      }
      if (question.part == Part.part1 &&
          stimuli[question.stimulusId]?.imagePath == null) {
        problems.add('Câu ${question.number}: thiếu ảnh');
      }
      if (question.isPrinted &&
          question.choices.length != (question.part == Part.part2 ? 3 : 4)) {
        problems.add(
          'Câu ${question.number}: có ${question.choices.length} lựa chọn',
        );
      }
    }

    for (final part in Part.values) {
      final count = inPart(part).length;
      if (fullTest && count != part.questionCount) {
        problems.add(
          '${part.label}: có $count câu, đề thật có ${part.questionCount}',
        );
      }
    }

    // Every speaker a script refers to must have a voice, or a line would be
    // read in the wrong accent or not at all.
    for (final stimulus in stimuli.values) {
      for (final line in stimulus.script) {
        if (!stimulus.speakers.containsKey(line.speakerId)) {
          problems.add(
            'Ngữ liệu ${stimulus.id}: thiếu giọng "${line.speakerId}"',
          );
        }
      }
    }

    return problems;
  }

  factory TestPack.fromJson(Map<String, dynamic> json) {
    final stimuli = {
      for (final raw in (json['stimuli'] as List? ?? const []))
        (raw as Map<String, dynamic>)['id'] as String: Stimulus.fromJson(raw),
    };
    return TestPack(
      id: json['id'] as String,
      title: json['title'] as String,
      author: json['author'] as String? ?? '',
      notes: json['notes'] as String? ?? '',
      stimuli: stimuli,
      questions:
          (json['questions'] as List)
              .cast<Map<String, dynamic>>()
              .map(Question.fromJson)
              .toList(growable: false)
            ..sort((a, b) => a.number.compareTo(b.number)),
    );
  }
}
