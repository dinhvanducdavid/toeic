/// What a question actually tests.
///
/// This taxonomy is the product. Telling a learner "you scored 650" is
/// useless — they cannot act on it. Telling them "you lose most of Part 3 on
/// speaker-intent questions, and most of Part 5 on word form" points at a
/// week of specific practice.
///
/// Every question in a pack carries exactly one [Skill], so every wrong
/// answer sharpens the picture. The tags are chosen to be *actionable*: each
/// one maps to a drill a learner can actually do.
library;

enum Part {
  /// Photographs — 6 questions.
  part1(number: 1, section: Section.listening, questionCount: 6),

  /// Question-Response — 25 questions.
  part2(number: 2, section: Section.listening, questionCount: 25),

  /// Conversations — 39 questions, 13 sets of 3.
  part3(number: 3, section: Section.listening, questionCount: 39),

  /// Talks — 30 questions, 10 sets of 3.
  part4(number: 4, section: Section.listening, questionCount: 30),

  /// Incomplete Sentences — 30 questions.
  part5(number: 5, section: Section.reading, questionCount: 30),

  /// Text Completion — 16 questions, 4 sets of 4.
  part6(number: 6, section: Section.reading, questionCount: 16),

  /// Reading Comprehension — 54 questions across single and multiple
  /// passages.
  part7(number: 7, section: Section.reading, questionCount: 54);

  const Part({
    required this.number,
    required this.section,
    required this.questionCount,
  });

  final int number;
  final Section section;

  /// How many questions this part has in a real test. Used to validate a
  /// pack before it is ever shown to a learner.
  final int questionCount;

  String get label => 'Part $number';

  /// Whether the question is driven by audio the learner hears once.
  bool get isListening => section == Section.listening;

  /// Parts whose questions arrive in sets sharing one stimulus.
  bool get isSetBased =>
      this == Part.part3 ||
      this == Part.part4 ||
      this == Part.part6 ||
      this == Part.part7;

  static Part fromNumber(int number) =>
      Part.values.firstWhere((p) => p.number == number);
}

enum Section {
  listening(label: 'Listening', questionCount: 100),
  reading(label: 'Reading', questionCount: 100);

  const Section({required this.label, required this.questionCount});

  final String label;
  final int questionCount;

  /// Official time allowance. Listening is paced by the audio itself;
  /// Reading is the one the learner must budget.
  Duration get allowance => this == Section.listening
      ? const Duration(minutes: 45)
      : const Duration(minutes: 75);
}

/// The specific ability a question probes.
///
/// Grouped by the part that uses it, because a drill is always part-shaped:
/// "practise Part 2 tag questions" is a session a learner can sit down and
/// do, whereas "practise inference" is not.
enum Skill {
  // --- Part 1: Photographs -------------------------------------------------
  photoPersonAction(
    part: Part.part1,
    label: 'Hành động của người',
    hint: 'Nghe kỹ động từ và thì tiếp diễn: ai đang làm gì.',
  ),
  photoObjectState(
    part: Part.part1,
    label: 'Trạng thái của vật',
    hint: 'Câu bị động và "has been placed/arranged" tả vật, không tả người.',
  ),
  photoLocation(
    part: Part.part1,
    label: 'Vị trí, giới từ',
    hint: 'next to / across from / leaning against — sai giới từ là sai câu.',
  ),

  // --- Part 2: Question-Response -------------------------------------------
  respWhQuestion(
    part: Part.part2,
    label: 'Câu hỏi WH',
    hint: 'Bắt chữ hỏi đầu câu. Who/When/Where quyết định loại đáp án.',
  ),
  respYesNo(
    part: Part.part2,
    label: 'Câu hỏi Yes/No',
    hint: 'Đáp án đúng thường KHÔNG bắt đầu bằng Yes/No.',
  ),
  respTagOrNegative(
    part: Part.part2,
    label: 'Câu hỏi đuôi, phủ định',
    hint: 'Bỏ phần đuôi đi, trả lời phần chính.',
  ),
  respStatement(
    part: Part.part2,
    label: 'Câu trần thuật',
    hint: 'Không phải câu hỏi — đáp lại ý, không trả lời thông tin.',
  ),
  respSoundTrap(
    part: Part.part2,
    label: 'Bẫy âm giống nhau',
    hint: 'Đáp án lặp lại âm trong câu hỏi gần như luôn sai.',
  ),

  // --- Part 3 & 4: Conversations and Talks ---------------------------------
  listenGist(
    part: Part.part3,
    label: 'Chủ đề, mục đích',
    hint: 'Câu đầu tiên của hội thoại thường chứa đáp án.',
  ),
  listenDetail(
    part: Part.part3,
    label: 'Chi tiết cụ thể',
    hint: 'Đọc trước câu hỏi, khoanh vùng từ khoá cần nghe.',
  ),
  listenInference(
    part: Part.part3,
    label: 'Suy luận',
    hint: 'Đáp án không có nguyên văn — phải suy ra từ ngữ cảnh.',
  ),
  listenSpeakerIntent(
    part: Part.part3,
    label: 'Ý định người nói',
    hint: '"Why does she say ...?" — nghe câu TRƯỚC và SAU câu được trích.',
  ),
  listenParaphrase(
    part: Part.part3,
    label: 'Diễn đạt lại',
    hint: 'Đáp án dùng từ khác với audio. Đây là bẫy phổ biến nhất.',
  ),
  listenGraphic(
    part: Part.part3,
    label: 'Kết hợp hình ảnh',
    hint: 'Thông tin cần nằm ở bảng/biểu, audio chỉ cho manh mối.',
  ),

  // --- Part 5 & 6: Grammar and vocabulary ----------------------------------
  grammarTense(
    part: Part.part5,
    label: 'Thì động từ',
    hint: 'Tìm mốc thời gian trong câu trước khi chọn.',
  ),
  grammarWordForm(
    part: Part.part5,
    label: 'Từ loại',
    hint: 'Nhìn vị trí trống: trước danh từ cần tính từ, sau động từ cần trạng từ.',
  ),
  grammarPreposition(
    part: Part.part5,
    label: 'Giới từ',
    hint: 'Học theo cụm cố định, đừng dịch từng từ.',
  ),
  grammarConjunction(
    part: Part.part5,
    label: 'Liên từ, mệnh đề',
    hint: 'Đếm số mệnh đề để biết cần liên từ hay giới từ.',
  ),
  grammarPronoun(
    part: Part.part5,
    label: 'Đại từ',
    hint: 'Xác định đại từ thay cho danh từ nào, số ít hay số nhiều.',
  ),
  vocabCollocation(
    part: Part.part5,
    label: 'Từ vựng, collocation',
    hint: 'Bốn đáp án cùng từ loại — phải biết nghĩa và cụm đi kèm.',
  ),
  textCohesion(
    part: Part.part6,
    label: 'Liên kết câu',
    hint: 'However/Therefore/Meanwhile — xét quan hệ với câu trước.',
  ),
  textInsertSentence(
    part: Part.part6,
    label: 'Chèn câu vào đoạn',
    hint:
        'Tìm đại từ và từ nối trong câu được chèn để biết nó nối với câu nào.',
  ),

  // --- Part 7: Reading Comprehension ---------------------------------------
  readScanning(
    part: Part.part7,
    label: 'Tìm thông tin',
    hint: 'Đáp án nằm nguyên văn. Quét từ khoá, đừng đọc cả bài.',
  ),
  readInference(
    part: Part.part7,
    label: 'Suy luận',
    hint: '"What is suggested/implied" — ghép nhiều chi tiết lại.',
  ),
  readVocabInContext(
    part: Part.part7,
    label: 'Từ vựng trong ngữ cảnh',
    hint: 'Thay từng đáp án vào câu gốc, chọn cái giữ nguyên nghĩa.',
  ),
  readCrossReference(
    part: Part.part7,
    label: 'Đối chiếu nhiều văn bản',
    hint: 'Đáp án cần ghép thông tin từ hai văn bản khác nhau.',
  ),
  readSentencePlacement(
    part: Part.part7,
    label: 'Vị trí câu',
    hint: 'Đọc câu trước và sau mỗi vị trí [1]-[4].',
  ),
  readPurpose(
    part: Part.part7,
    label: 'Mục đích văn bản',
    hint: 'Thường nằm ở câu đầu hoặc câu cuối.',
  );

  const Skill({required this.part, required this.label, required this.hint});

  /// The part this skill belongs to. Part 4 reuses the Part 3 listening
  /// skills and Part 6 reuses some Part 5 ones, so this is the *home* part
  /// for grouping, not a constraint on where it may appear.
  final Part part;

  /// Vietnamese label — the learner reads this, and they are Vietnamese.
  final String label;

  /// One line of actionable advice shown next to a weakness. Not a
  /// grammar lesson: a thing to do differently next time.
  final String hint;

  static Skill? byName(String name) {
    for (final skill in Skill.values) {
      if (skill.name == name) return skill;
    }
    return null;
  }
}
