import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

import '../../data/app_store.dart';
import '../../data/speech.dart';
import '../../domain/exam_session.dart';
import '../../domain/skill.dart';
import '../../domain/test_pack.dart';
import '../theme/app_theme.dart';
import '../theme/palette.dart';
import '../widgets/answer_pad.dart';
import '../widgets/audio_bar.dart';
import '../widgets/kit.dart';
import '../widgets/photo_card.dart';

/// The exam surface.
///
/// The quietest screen in the app, on purpose. No accent colour, no
/// gradient, no celebration — anything decorative here is competing with a
/// reading passage for the learner's attention, and the passage has to win.
///
/// Three things are always visible because each one is a decision the
/// learner makes under time pressure: how long is left, which question they
/// are on, and whether they flagged it.
class ExamScreen extends StatefulWidget {
  const ExamScreen({
    super.key,
    required this.pack,
    required this.session,
    required this.onSave,
    required this.speech,
    required this.voiceFor,
    required this.padFor,
    required this.onPad,
  });

  final TestPack pack;

  /// Continued from where it was left; pass a new one to start over.
  final ExamSession session;

  /// Called whenever there is something worth keeping. The screen pops with
  /// the session once it is handed in, and with nothing if it was left.
  final ValueChanged<ExamSession> onSave;

  final Speech speech;
  final String? Function(VoiceSpec) voiceFor;

  final PadLayout Function({required bool passage}) padFor;
  final void Function(PadLayout pad, {required bool passage}) onPad;

  List<Question> get questions => pack.questions;

  @override
  State<ExamScreen> createState() => _ExamScreenState();
}

class _ExamScreenState extends State<ExamScreen> {
  late final ExamSession _session = widget.session;
  Map<int, int> get _answers => _session.answers;
  Set<int> get _flagged => _session.flagged;

  /// The question being answered.
  late int _index = _session.index.clamp(0, widget.questions.length - 1);

  /// Question positions on each page. The questions about one conversation
  /// or talk share a page, because all of them have to be in view while it
  /// plays; everything else gets a page of its own.
  late final List<List<int>> _pages = () {
    final pages = <List<int>>[];
    for (final (i, q) in widget.questions.indexed) {
      final last = pages.isEmpty ? null : widget.questions[pages.last.last];
      if (q.part.isListening &&
          q.part.isSetBased &&
          q.stimulusId != null &&
          q.stimulusId == last?.stimulusId) {
        pages.last.add(i);
      } else {
        pages.add([i]);
      }
    }
    return pages;
  }();
  int get _page => _pages.indexWhere((page) => page.contains(_index));
  bool get _onLastPage => _page == _pages.length - 1;

  late final _controller = PageController(initialPage: _page);
  late final _player = ScriptPlayer(widget.speech, widget.voiceFor)
    ..holdAwake = widget.pack.paced && widget.pack.hasListening;

  /// The recordings run the test, as on the day.
  bool get _paced => widget.pack.paced && _question.part.isListening;

  /// This page's recording has been heard to the end.
  bool _scriptDone = false;

  /// Seconds until the next recording. Turning the page early does not bring
  /// it forward; what is left is time to read the next questions.
  int _gapLeft = 0;

  /// No turning the page while a recording is due or running, unless the
  /// phone cannot play it at all.
  bool get _waiting => _paced && !_scriptDone && !_player.unavailable;

  /// Where the pages that can be turned freely begin.
  late final int _firstOpenPage = !widget.pack.paced
      ? 0
      : _pages
            .indexWhere(
              (page) => !widget.questions[page.first].part.isListening,
            )
            .clamp(0, _pages.length);

  /// Whether the learner may turn to this page.
  bool _canOpen(int page) =>
      page >= 0 &&
      page < _pages.length &&
      (!widget.pack.paced ||
          (page == _page + 1 && !_waiting) ||
          (!_question.part.isListening &&
              !widget.questions[_pages[page].first].part.isListening));

  /// Time worked before this screen opened, plus the time since.
  late final Duration _before = _session.elapsed;
  late Duration _shownSince = _before;
  final _watch = Stopwatch()..start();
  Duration get _elapsed => _before + _watch.elapsed;

  /// Stops the clock while the app is out of sight, and saves, because the
  /// system may not bring it back.
  late final AppLifecycleListener _lifecycle;

  /// Where the learner stopped reading each passage, so the next question on
  /// the same text opens at that spot instead of back at the top.
  final _readingOffsets = <String, double>{};

  /// Share of the height given to the passage. Set by dragging the divider.
  double _split = 0.55;

  late PadLayout _plainPad = widget.padFor(passage: false);
  late PadLayout _passagePad = widget.padFor(passage: true);
  bool get _hasPassage =>
      !_question.part.isListening &&
      (widget.pack.stimulusFor(_question)?.passages.isNotEmpty ?? false);
  PadLayout get _pad => _hasPassage ? _passagePad : _plainPad;

  Timer? _ticker;
  bool _submitted = false;

  @override
  void initState() {
    super.initState();
    _lifecycle = AppLifecycleListener(
      onHide: () {
        _watch.stop();
        _player.stop();
        _save();
      },
      onShow: () {
        _watch.start();
        // What was cut off is played again from the top.
        if (_paced && !_scriptDone && _gapLeft == 0) _listen();
      },
    );
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted) _autoplay();
    });
    _ticker = Timer.periodic(const Duration(seconds: 1), (_) {
      if (_remaining == Duration.zero) {
        return _submit();
      }
      if (_watch.isRunning && _gapLeft > 0 && --_gapLeft == 0) _gapOver();
      if (!_submitted) setState(() {});
    });
  }

  /// Null where the audio sets the pace.
  Duration? get _remaining {
    final allowance = widget.pack.allowance;
    if (allowance == null) return null;
    final onReading = !_question.part.isListening;
    final left =
        allowance -
        _session.readingTime(widget.pack) -
        (onReading ? _elapsed - _shownSince : Duration.zero);
    return left.isNegative ? Duration.zero : left;
  }

  /// Parts 1 and 2 play by themselves. A conversation or talk waits for a
  /// tap, so there is time to read its questions first; in an exam that
  /// time is whatever was left over from the page before.
  void _autoplay() {
    if (!_question.part.isListening) {
      _gapLeft = 0;
    } else if (_paced ? _gapLeft == 0 : !_question.part.isSetBased) {
      _listen();
    }
  }

  /// What the narrator says before the recording.
  String? get _lead {
    final Question(:part, :number) = _question;
    if (part == Part.part1) return 'Number $number. Look at the picture.';
    if (!widget.pack.paced) return null;
    if (part == Part.part2) return 'Number $number.';
    final page = _pages[_page].map((i) => widget.questions[i]);
    final graphic = widget.pack.stimulusFor(_question)!.passages;
    return 'Questions ${page.first.number} through ${page.last.number} refer '
        'to the following '
        '${part == Part.part3 ? 'conversation' : 'talk'}'
        '${graphic.isEmpty ? '' : ' and ${graphic.first.kind}'}.';
  }

  /// Seconds to answer. The real test leaves 5 after each question of Parts
  /// 1 and 2. In Parts 3 and 4 it reads each question out, about 3 seconds,
  /// and leaves 8, or 12 for a graphic.
  int get _answerTime {
    if (!_question.part.isSetBased) return 5;
    return _pages[_page].length * 11 + (_showsGraphic ? 4 : 0);
  }

  bool get _showsGraphic =>
      widget.pack.stimulusFor(_question)?.passages.isNotEmpty ?? false;

  Future<void> _listen() async {
    final stimulus = widget.pack.stimulusFor(_question);
    if (stimulus == null) return;
    final finished = await _player.play(stimulus, lead: _lead);
    if (!finished ||
        !mounted ||
        _submitted ||
        _question.stimulusId != stimulus.id) {
      return;
    }
    if (_paced) {
      setState(() {
        _scriptDone = true;
        _gapLeft = _answerTime;
      });
    } else if (!_question.part.isSetBased &&
        _answers.containsKey(_question.number)) {
      // An answer given while the options were still being read out waits
      // until now to turn the page.
      _next();
    }
  }

  void _gapOver() {
    if (!_scriptDone) {
      _listen();
    } else if (_onLastPage) {
      _submit();
    } else {
      _next();
    }
  }

  String? get _pacedStatus => !_paced
      ? null
      : _scriptDone
      ? 'Trả lời · còn $_gapLeft giây'
      : _gapLeft > 0
      ? 'Đọc trước câu hỏi · phát sau $_gapLeft giây'
      : 'Đang phát, chỉ phát một lần';

  /// Charges the time since the last page turn to the question on screen.
  void _bankTime() {
    final now = _elapsed;
    _session.times.update(
      _question.number,
      (t) => t + now - _shownSince,
      ifAbsent: () => now - _shownSince,
    );
    _shownSince = now;
    _session.elapsed = now;
  }

  void _save() {
    if (_submitted) return;
    _bankTime();
    _session.index = _index;
    widget.onSave(_session);
  }

  void _submit() {
    if (_submitted) return;
    _submitted = true;
    _player.stop();
    _ticker?.cancel();
    _bankTime();
    // Closes the answer sheet or a dialog if the clock ran out behind one.
    final route = ModalRoute.of(context)!;
    Navigator.of(context)
      ..popUntil((r) => r == route)
      ..pop(_session);
  }

  Future<bool> _confirm(String title, String body, String action) async =>
      await showDialog<bool>(
        context: context,
        builder: (context) => AlertDialog(
          title: Text(title),
          content: Text(body),
          actions: [
            TextButton(
              onPressed: () => Navigator.of(context).pop(false),
              child: const Text('Làm tiếp'),
            ),
            TextButton(
              onPressed: () => Navigator.of(context).pop(true),
              child: Text(action),
            ),
          ],
        ),
      ) ??
      false;

  Future<void> _askSubmit() async {
    final blanks = widget.questions.length - _answers.length;
    if (blanks == 0 ||
        await _confirm('Nộp bài?', 'Còn $blanks câu chưa trả lời.', 'Nộp')) {
      if (mounted) _submit();
    }
  }

  Future<void> _askLeave() async {
    if (await _confirm(
          'Thoát?',
          'Bài làm được lưu và đồng hồ dừng lại. '
              'Lần sau bạn làm tiếp từ câu này.',
          'Thoát',
        ) &&
        mounted) {
      _save();
      Navigator.of(context).pop();
    }
  }

  Question get _question => widget.questions[_index];

  void _setPad(PadLayout pad) {
    final passage = _hasPassage;
    setState(() => passage ? _passagePad = pad : _plainPad = pad);
    widget.onPad(pad, passage: passage);
  }

  /// The pad stays put while pages turn under it, so a second tap in a hurry
  /// would land on the next question before it can be read.
  void _chooseFromPad(int choice) {
    final page = _controller.page ?? _page.toDouble();
    if ((page - _page).abs() < 0.01) _choose(choice);
  }

  void _focus(int index) {
    if (index == _index) return;
    _bankTime();
    setState(() => _index = index);
  }

  void _choose(int choice) {
    HapticFeedback.selectionClick();
    final previous = _answers[_question.number];
    if (previous != null && previous != choice) {
      _session.changed.add(_question.number);
    }
    setState(() => _answers[_question.number] = choice);
    _save();

    // On a page of several, move on to the next one still open.
    final open = _pages[_page].where(
      (i) => !_answers.containsKey(widget.questions[i].number),
    );
    if (open.isNotEmpty) return _focus(open.first);

    // Auto-advance only where a question stands alone. In Parts 3, 4, 6 and
    // 7 the next question shares the passage, so jumping would pull the
    // learner away from text they are still reading.
    if (!_paced &&
        !_question.part.isSetBased &&
        !_onLastPage &&
        _player.playing == null) {
      // Only if still on the same question: a quick second tap must not turn
      // two pages and skip one.
      final from = _index;
      Future.delayed(const Duration(milliseconds: 180), () {
        if (mounted && _index == from) _next();
      });
    }
  }

  void _next() {
    if (_onLastPage) return;
    _controller.nextPage(duration: Metrics.normal, curve: Metrics.emphasised);
  }

  void _previous() {
    if (_page == 0) return;
    _controller.previousPage(
      duration: Metrics.normal,
      curve: Metrics.emphasised,
    );
  }

  @override
  void dispose() {
    _ticker?.cancel();
    _lifecycle.dispose();
    _player.dispose();
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;

    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _askLeave();
      },
      child: Scaffold(
        body: SafeArea(
          child: Column(
            children: [
              _ExamBar(
                index: _index,
                clock: _paced ? _elapsed : _remaining ?? _elapsed,
                countsDown: !_paced && _remaining != null,
                total: widget.questions.length,
                question: _question,
                flagged: _flagged.contains(_question.number),
                onFlag: () => setState(() {
                  HapticFeedback.lightImpact();
                  _flagged.contains(_question.number)
                      ? _flagged.remove(_question.number)
                      : _flagged.add(_question.number);
                }),
                onSheet: _openSheet,
              ),
              Expanded(
                child: Stack(
                  children: [
                    PageView.builder(
                      controller: _controller,
                      // An exam's Listening pages turn only with the test,
                      // and Reading must not be swiped back into them.
                      physics: _paced
                          ? const NeverScrollableScrollPhysics()
                          : _NoWayBack(firstPage: _firstOpenPage),
                      onPageChanged: (page) {
                        _bankTime();
                        _scriptDone = false;
                        setState(
                          () => _index = _pages[page].firstWhere(
                            (i) => !_answers.containsKey(
                              widget.questions[i].number,
                            ),
                            orElse: () => _pages[page].first,
                          ),
                        );
                        // Between two recordings of an exam nothing plays,
                        // and the screen has to stay on.
                        if (!_paced) _player.stop();
                        _save();
                        _autoplay();
                      },
                      itemCount: _pages.length,
                      itemBuilder: (context, page) => _QuestionView(
                        pack: widget.pack,
                        questions: [
                          for (final i in _pages[page]) widget.questions[i],
                        ],
                        active: _question,
                        answers: _answers,
                        onChoose: (question, choice) {
                          _focus(widget.questions.indexOf(question));
                          _choose(choice);
                        },
                        player: _player,
                        onListen: _listen,
                        status: _pacedStatus,
                        bottomSpace: _pad.visible ? AnswerPad.thickness : 0,
                        split: _split,
                        onSplit: (value) => setState(() => _split = value),
                        readingOffsets: _readingOffsets,
                      ),
                    ),
                    if (_pad.visible)
                      Positioned.fill(
                        child: AnswerPad(
                          count: _question.choiceCount,
                          chosen: _answers[_question.number],
                          onChoose: _chooseFromPad,
                          layout: _pad,
                          onLayout: _setPad,
                        ),
                      ),
                  ],
                ),
              ),
              _ExamFooter(
                canGoBack: _canOpen(_page - 1),
                isLast: _onLastPage,
                answered: _answers.length,
                total: widget.questions.length,
                padVisible: _pad.visible,
                onTogglePad: () => _setPad((
                  x: _pad.x,
                  y: _pad.y,
                  vertical: _pad.vertical,
                  visible: !_pad.visible,
                )),
                onPrevious: _previous,
                onNext: _waiting
                    ? null
                    : _onLastPage
                    ? _askSubmit
                    : _next,
              ),
            ],
          ),
        ),
        backgroundColor: scheme.surfaceContainerLowest,
      ),
    );
  }

  void _openSheet() {
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (context) => _AnswerSheet(
        questions: widget.questions,
        answers: _answers,
        flagged: _flagged,
        current: _index,
        onJump: (i) {
          final page = _pages.indexWhere((page) => page.contains(i));
          if (page != _page && !_canOpen(page)) return;
          Navigator.of(context).pop();
          if (page != _page) _controller.jumpToPage(page);
          _focus(i);
        },
      ),
    );
  }
}

/// Stops swiping before [firstPage].
class _NoWayBack extends ScrollPhysics {
  const _NoWayBack({required this.firstPage, super.parent});

  final int firstPage;

  @override
  _NoWayBack applyTo(ScrollPhysics? ancestor) =>
      _NoWayBack(firstPage: firstPage, parent: buildParent(ancestor));

  @override
  double applyBoundaryConditions(ScrollMetrics position, double value) {
    final edge = firstPage * position.viewportDimension;
    if (firstPage > 0 && value < edge && value < position.pixels) {
      return value - (position.pixels < edge ? position.pixels : edge);
    }
    return super.applyBoundaryConditions(position, value);
  }
}

/// Top bar: clock, position, flag.
class _ExamBar extends StatelessWidget {
  const _ExamBar({
    required this.index,
    required this.clock,
    required this.countsDown,
    required this.total,
    required this.question,
    required this.flagged,
    required this.onFlag,
    required this.onSheet,
  });

  final int index;
  final Duration clock;
  final bool countsDown;
  final int total;
  final Question question;
  final bool flagged;
  final VoidCallback onFlag;
  final VoidCallback onSheet;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final partColour = Palette.forPart(question.part.number);

    return Container(
      padding: const EdgeInsets.fromLTRB(Metrics.md, Metrics.sm, Metrics.sm, 0),
      child: Column(
        children: [
          Row(
            children: [
              StatusChip(label: question.part.label, colour: partColour),
              const SizedBox(width: Metrics.sm),
              Expanded(
                child: Text(
                  'Câu ${question.number}',
                  maxLines: 1,
                  overflow: TextOverflow.ellipsis,
                  style: AppType.numeric(15)
                      .copyWith(color: scheme.onSurfaceVariant),
                ),
              ),
              // The clock is the loudest thing here because it is the
              // constraint the whole test is built around.
              _Timer(time: clock, countsDown: countsDown),
              IconButton(
                onPressed: onFlag,
                icon: Icon(
                  flagged
                      ? Icons.bookmark_rounded
                      : Icons.bookmark_border_rounded,
                  color: flagged ? Palette.flag : scheme.onSurfaceVariant,
                ),
                tooltip: 'Đánh dấu xem lại',
              ),
              IconButton(
                onPressed: onSheet,
                icon: const Icon(Icons.grid_view_rounded),
                tooltip: 'Phiếu trả lời',
              ),
            ],
          ),
          const SizedBox(height: Metrics.sm),
          ClipRRect(
            borderRadius: BorderRadius.circular(2),
            child: LinearProgressIndicator(
              value: (index + 1) / total,
              minHeight: 3,
              backgroundColor: scheme.surfaceContainerHighest,
              valueColor: AlwaysStoppedAnimation(partColour),
            ),
          ),
        ],
      ),
    );
  }
}

class _Timer extends StatelessWidget {
  const _Timer({required this.time, required this.countsDown});

  final Duration time;

  /// False where there is no limit and [time] is just time spent.
  final bool countsDown;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final minutes = time.inMinutes;
    // Turns amber for the last two minutes. Not red: red reads as an error, and the
    // learner has not made one — they just need to speed up.
    final urgent = countsDown && minutes < 2;

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
      decoration: BoxDecoration(
        color: urgent
            ? Palette.flag.withValues(alpha: 0.15)
            : scheme.surfaceContainerHigh,
        borderRadius: Metrics.chipRadius,
      ),
      child: Text(
        '${minutes.toString().padLeft(2, '0')}:'
        '${(time.inSeconds % 60).toString().padLeft(2, '0')}',
        style: AppType.numeric(
          15,
          weight: 700,
        ).copyWith(color: urgent ? Palette.flag : scheme.onSurface),
      ),
    );
  }
}

/// One question with its stimulus.
class _QuestionView extends StatelessWidget {
  const _QuestionView({
    required this.pack,
    required this.questions,
    required this.active,
    required this.answers,
    required this.onChoose,
    required this.player,
    required this.onListen,
    required this.status,
    required this.bottomSpace,
    required this.split,
    required this.onSplit,
    required this.readingOffsets,
  });

  final TestPack pack;

  /// More than one only for a conversation or talk.
  final List<Question> questions;

  /// The question the answer pad acts on.
  final Question active;
  final Map<int, int> answers;
  final void Function(Question question, int choice) onChoose;
  final ScriptPlayer player;
  final VoidCallback onListen;

  /// What an exam is doing with the recording; null in practice.
  final String? status;

  /// Extra room to scroll the last option clear of the answer pad.
  final double bottomSpace;
  final double split;
  final ValueChanged<double> onSplit;
  final Map<String, double> readingOffsets;

  @override
  Widget build(BuildContext context) {
    final question = questions.first;
    final stimulus = pack.stimulusFor(question);
    final passages = stimulus?.passages ?? const <Passage>[];
    final listening = question.part.isListening && stimulus != null;

    final answerList = SingleChildScrollView(
      padding: EdgeInsets.fromLTRB(
        Metrics.md,
        Metrics.md,
        Metrics.md,
        Metrics.xl + bottomSpace,
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          if (listening) ...[
            if (stimulus.imagePath case final path?) ...[
              PhotoCard(path: path),
              const SizedBox(height: Metrics.md),
            ],
            AudioBar(
              player: player,
              stimulus: stimulus,
              hint: question.part.isSetBased
                  ? 'Đọc trước câu hỏi rồi bấm để nghe'
                  : 'Bấm để nghe',
              onPlay: onListen,
              status: status,
            ),
            const SizedBox(height: Metrics.md),
            // The graphic of a graphic question.
            for (final passage in passages) ...[
              _PassageCard(passage: passage),
              const SizedBox(height: Metrics.md),
            ],
          ],
          for (final q in questions)
            _QuestionBlock(
              key: ValueKey(q.number),
              question: q,
              numbered: questions.length > 1,
              first: q == questions.first,
              active: questions.length > 1 && q.number == active.number,
              chosen: answers[q.number],
              onChoose: (choice) => onChoose(q, choice),
            ),
        ],
      ),
    );
    if (stimulus == null || passages.isEmpty || listening) return answerList;

    // Text above, question below, each scrolling on its own: the learner can
    // look something up without losing sight of what is being asked.
    return LayoutBuilder(
      builder: (context, constraints) {
        final height = constraints.maxHeight;
        return Column(
          children: [
            SizedBox(
              height: (height - _SplitHandle.height) * split,
              child: _PassagePane(
                stimulusId: stimulus.id,
                passages: passages,
                blank: question.part == Part.part6 ? question.number : null,
                offsets: readingOffsets,
              ),
            ),
            _SplitHandle(
              onDrag: (dy) => onSplit((split + dy / height).clamp(0.2, 0.75)),
            ),
            Expanded(child: answerList),
          ],
        );
      },
    );
  }
}

/// One question and its options.
class _QuestionBlock extends StatefulWidget {
  const _QuestionBlock({
    super.key,
    required this.question,
    required this.numbered,
    required this.first,
    required this.active,
    required this.chosen,
    required this.onChoose,
  });

  final Question question;

  /// Whether to print the number, needed once several share a page.
  final bool numbered;
  final bool first;
  final bool active;
  final int? chosen;
  final ValueChanged<int> onChoose;

  @override
  State<_QuestionBlock> createState() => _QuestionBlockState();
}

class _QuestionBlockState extends State<_QuestionBlock> {
  @override
  void initState() {
    super.initState();
    // Reached from the answer sheet. The first question is in view anyway,
    // and scrolling to it would hide the play button above.
    if (widget.active && !widget.first) _reveal();
  }

  @override
  void didUpdateWidget(_QuestionBlock old) {
    super.didUpdateWidget(old);
    if (widget.active && !old.active) _reveal();
  }

  void _reveal() {
    // After layout; its position is not known before.
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted) return;
      Scrollable.ensureVisible(
        context,
        alignment: 0.1,
        duration: Metrics.normal,
        curve: Metrics.easeOut,
      );
    });
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final question = widget.question;
    return Padding(
      padding: EdgeInsets.only(bottom: widget.numbered ? Metrics.lg : 0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          if (question.prompt.isNotEmpty) ...[
            Text(
              widget.numbered
                  ? '${question.number}. ${question.prompt}'
                  : question.prompt,
              style: AppType.passage.copyWith(
                color: widget.active ? scheme.primary : scheme.onSurface,
                fontWeight: FontWeight.w600,
              ),
            ),
            SizedBox(height: widget.numbered ? Metrics.sm : Metrics.md),
          ],

          // Parts 1 and 2 print nothing at all — the learner hears the
          // options and marks a bubble. Showing bare letters is not a
          // shortcut, it is what the real answer sheet looks like.
          if (!question.isPrinted)
            _BubbleRow(
              count: question.choiceCount,
              chosen: widget.chosen,
              onChoose: widget.onChoose,
            )
          else
            for (var i = 0; i < question.choices.length; i++)
              Padding(
                padding: const EdgeInsets.only(bottom: Metrics.sm),
                child: _Option(
                  letter: String.fromCharCode(65 + i),
                  text: question.choices[i],
                  selected: widget.chosen == i,
                  onTap: () => widget.onChoose(i),
                ),
              ),
        ],
      ),
    );
  }
}

/// The divider between passage and question.
class _SplitHandle extends StatelessWidget {
  const _SplitHandle({required this.onDrag});

  static const height = 28.0;

  final ValueChanged<double> onDrag;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Semantics(
      label: 'Kéo để đổi cỡ khung đọc',
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onVerticalDragUpdate: (details) => onDrag(details.delta.dy),
        child: Container(
          height: height,
          decoration: BoxDecoration(
            border: Border(top: BorderSide(color: scheme.outline)),
          ),
          alignment: Alignment.center,
          child: Container(
            width: 40,
            height: 4,
            decoration: BoxDecoration(
              color: scheme.onSurfaceVariant.withValues(alpha: 0.5),
              borderRadius: BorderRadius.circular(2),
            ),
          ),
        ),
      ),
    );
  }
}

class _PassagePane extends StatefulWidget {
  const _PassagePane({
    required this.stimulusId,
    required this.passages,
    required this.blank,
    required this.offsets,
  });

  final String stimulusId;
  final List<Passage> passages;
  final int? blank;
  final Map<String, double> offsets;

  @override
  State<_PassagePane> createState() => _PassagePaneState();
}

class _PassagePaneState extends State<_PassagePane> {
  late final ScrollController _scroll = ScrollController(
    initialScrollOffset: widget.offsets[widget.stimulusId] ?? 0,
  )..addListener(() => widget.offsets[widget.stimulusId] = _scroll.offset);

  @override
  void dispose() {
    _scroll.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scrollbar(
      controller: _scroll,
      child: SingleChildScrollView(
        controller: _scroll,
        padding: const EdgeInsets.all(Metrics.md),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            for (final (i, passage) in widget.passages.indexed) ...[
              if (i > 0) const SizedBox(height: Metrics.md),
              _PassageCard(passage: passage, blank: widget.blank),
            ],
          ],
        ),
      ),
    );
  }
}

class _PassageCard extends StatelessWidget {
  const _PassageCard({required this.passage, this.blank});

  final Passage passage;

  /// The Part 6 blank being asked about, highlighted in the text.
  final int? blank;

  List<TextSpan> _spans(ColorScheme scheme) {
    final marker = blank == null ? null : '___($blank)___';
    final at = marker == null ? -1 : passage.body.indexOf(marker);
    if (at < 0) return [TextSpan(text: passage.body)];
    return [
      TextSpan(text: passage.body.substring(0, at)),
      TextSpan(
        text: marker,
        style: TextStyle(
          color: scheme.primary,
          backgroundColor: scheme.primary.withValues(alpha: 0.14),
        ),
      ),
      TextSpan(text: passage.body.substring(at + marker!.length)),
    ];
  }

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return AppCard(
      padding: const EdgeInsets.all(Metrics.md),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            passage.kind.toUpperCase(),
            style: AppType.overline.copyWith(color: scheme.onSurfaceVariant),
          ),
          if (passage.heading != null) ...[
            const SizedBox(height: 6),
            Text(
              passage.heading!,
              style: AppType.subtitle.copyWith(color: scheme.onSurface),
            ),
          ],
          const SizedBox(height: Metrics.sm),
          // SelectableText so a learner can highlight a phrase while
          // reading, which is what they would do on paper.
          SelectableText.rich(
            TextSpan(children: _spans(scheme)),
            style: AppType.passage.copyWith(color: scheme.onSurface),
          ),
        ],
      ),
    );
  }
}

/// A printed answer option.
class _Option extends StatelessWidget {
  const _Option({
    required this.letter,
    required this.text,
    required this.selected,
    required this.onTap,
  });

  final String letter;
  final String text;
  final bool selected;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;

    return GestureDetector(
      onTap: onTap,
      behavior: HitTestBehavior.opaque,
      child: AnimatedContainer(
        duration: Metrics.fast,
        curve: Metrics.easeOut,
        constraints: const BoxConstraints(minHeight: Metrics.touchTarget),
        padding: const EdgeInsets.symmetric(
          horizontal: Metrics.md,
          vertical: 12,
        ),
        decoration: BoxDecoration(
          color: selected
              ? scheme.primary.withValues(alpha: 0.12)
              : scheme.surface,
          borderRadius: BorderRadius.circular(Metrics.radiusMd),
          border: Border.all(
            color: selected ? scheme.primary : scheme.outline,
            width: selected ? 2 : 1,
          ),
        ),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            AnimatedContainer(
              duration: Metrics.fast,
              width: 28,
              height: 28,
              decoration: BoxDecoration(
                color: selected ? scheme.primary : Colors.transparent,
                shape: BoxShape.circle,
                border: Border.all(
                  color: selected ? scheme.primary : scheme.outline,
                  width: 1.5,
                ),
              ),
              child: Center(
                child: Text(
                  letter,
                  style: AppType.label.copyWith(
                    color: selected ? Colors.white : scheme.onSurfaceVariant,
                  ),
                ),
              ),
            ),
            const SizedBox(width: Metrics.sm + 2),
            Expanded(
              child: Padding(
                padding: const EdgeInsets.only(top: 3),
                child: Text(
                  text,
                  style: AppType.choice.copyWith(color: scheme.onSurface),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Bare A/B/C(/D) bubbles for Parts 1 and 2.
class _BubbleRow extends StatelessWidget {
  const _BubbleRow({
    required this.count,
    required this.chosen,
    required this.onChoose,
  });

  final int count;
  final int? chosen;
  final ValueChanged<int> onChoose;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    // Four do not fit a narrow phone at full size.
    return FittedBox(
      fit: BoxFit.scaleDown,
      child: Row(
        children: [
          for (var i = 0; i < count; i++)
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: Metrics.sm),
              child: GestureDetector(
                onTap: () => onChoose(i),
                child: AnimatedContainer(
                  duration: Metrics.fast,
                  width: 72,
                  height: 72,
                  decoration: BoxDecoration(
                    color: chosen == i ? scheme.primary : scheme.surface,
                    shape: BoxShape.circle,
                    border: Border.all(
                      color: chosen == i ? scheme.primary : scheme.outline,
                      width: chosen == i ? 0 : 1.5,
                    ),
                  ),
                  child: Center(
                    child: Text(
                      String.fromCharCode(65 + i),
                      style: AppType.scoreLarge.copyWith(
                        fontSize: 26,
                        color: chosen == i ? Colors.white : scheme.onSurface,
                      ),
                    ),
                  ),
                ),
              ),
            ),
        ],
      ),
    );
  }
}

class _ExamFooter extends StatelessWidget {
  const _ExamFooter({
    required this.canGoBack,
    required this.isLast,
    required this.answered,
    required this.total,
    required this.padVisible,
    required this.onTogglePad,
    required this.onPrevious,
    required this.onNext,
  });

  final bool canGoBack;
  final bool isLast;
  final int answered;
  final int total;
  final bool padVisible;
  final VoidCallback onTogglePad;
  final VoidCallback onPrevious;
  final VoidCallback? onNext;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Container(
      padding: const EdgeInsets.all(Metrics.md),
      decoration: BoxDecoration(
        color: scheme.surface,
        border: Border(top: BorderSide(color: scheme.outline)),
      ),
      child: Row(
        children: [
          IconButton.filledTonal(
            onPressed: canGoBack ? onPrevious : null,
            icon: const Icon(Icons.arrow_back_rounded),
          ),
          const SizedBox(width: Metrics.sm),
          Expanded(
            child: Text(
              'Đã làm $answered/$total',
              textAlign: TextAlign.center,
              style: AppType.caption.copyWith(color: scheme.onSurfaceVariant),
            ),
          ),
          IconButton(
            onPressed: onTogglePad,
            isSelected: padVisible,
            icon: const Icon(Icons.touch_app_outlined),
            selectedIcon: Icon(Icons.touch_app_rounded, color: scheme.primary),
            tooltip: padVisible ? 'Ẩn thanh đáp án' : 'Hiện thanh đáp án',
          ),
          const SizedBox(width: Metrics.sm),
          AppButton(
            label: isLast ? 'Nộp bài' : 'Tiếp',
            icon: isLast ? Icons.check_rounded : Icons.arrow_forward_rounded,
            tone: isLast ? ButtonTone.gold : ButtonTone.primary,
            expand: false,
            onTap: onNext,
          ),
        ],
      ),
    );
  }
}

/// The answer sheet, as a grid.
///
/// Mirrors the paper sheet a learner will actually face, and makes the two
/// questions they care about answerable at a glance: what have I skipped,
/// and what did I flag to come back to.
class _AnswerSheet extends StatelessWidget {
  const _AnswerSheet({
    required this.questions,
    required this.answers,
    required this.flagged,
    required this.current,
    required this.onJump,
  });

  final List<Question> questions;
  final Map<int, int> answers;
  final Set<int> flagged;
  final int current;
  final ValueChanged<int> onJump;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final blanks = questions
        .where((q) => !answers.containsKey(q.number))
        .length;

    return Container(
      constraints: BoxConstraints(
        maxHeight: MediaQuery.sizeOf(context).height * 0.75,
      ),
      decoration: BoxDecoration(
        color: scheme.surface,
        borderRadius: const BorderRadius.vertical(
          top: Radius.circular(Metrics.radiusXl),
        ),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          const SizedBox(height: Metrics.sm),
          Container(
            width: 36,
            height: 4,
            decoration: BoxDecoration(
              color: scheme.outline,
              borderRadius: BorderRadius.circular(2),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(Metrics.md),
            child: Row(
              children: [
                Expanded(
                  child: Text(
                    'Phiếu trả lời',
                    style: AppType.title.copyWith(color: scheme.onSurface),
                  ),
                ),
                if (blanks > 0)
                  StatusChip(
                    label: 'Còn trống $blanks',
                    colour: Palette.blank,
                    icon: Icons.radio_button_unchecked_rounded,
                  ),
              ],
            ),
          ),
          Flexible(
            child: GridView.builder(
              padding: const EdgeInsets.fromLTRB(
                Metrics.md,
                0,
                Metrics.md,
                Metrics.xl,
              ),
              gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                crossAxisCount: 6,
                mainAxisSpacing: Metrics.sm,
                crossAxisSpacing: Metrics.sm,
                childAspectRatio: 1.1,
              ),
              itemCount: questions.length,
              itemBuilder: (context, i) {
                final question = questions[i];
                final answered = answers.containsKey(question.number);
                final isFlagged = flagged.contains(question.number);
                final isCurrent = i == current;

                return GestureDetector(
                  onTap: () => onJump(i),
                  child: Container(
                    decoration: BoxDecoration(
                      color: answered
                          ? scheme.primary.withValues(alpha: 0.15)
                          : scheme.surfaceContainerHigh,
                      borderRadius: BorderRadius.circular(Metrics.radiusSm),
                      border: Border.all(
                        color: isCurrent
                            ? scheme.primary
                            : isFlagged
                            ? Palette.flag
                            : Colors.transparent,
                        width: 2,
                      ),
                    ),
                    child: Stack(
                      children: [
                        Center(
                          child: Text(
                            '${question.number}',
                            style: AppType.numeric(14).copyWith(
                              color: answered
                                  ? scheme.primary
                                  : scheme.onSurfaceVariant,
                            ),
                          ),
                        ),
                        if (isFlagged)
                          const Positioned(
                            top: 3,
                            right: 3,
                            child: Icon(
                              Icons.bookmark_rounded,
                              size: 10,
                              color: Palette.flag,
                            ),
                          ),
                      ],
                    ),
                  ),
                );
              },
            ),
          ),
        ],
      ),
    );
  }
}
