import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter_tts/flutter_tts.dart';

import '../domain/test_pack.dart';

/// One voice installed on this device.
class DeviceVoice {
  const DeviceVoice({
    required this.name,
    required this.locale,
    this.needsNetwork = false,
    this.installed = true,
  });

  /// The engine's identifier. Android gives no gender and no friendly name.
  final String name;
  final String locale;
  final bool needsNetwork;

  /// False for voices the engine offers but has not downloaded.
  final bool installed;

  /// Google's voices whose gender is known, from their measured pitch: women
  /// at 190-240 Hz, men at 109-150 Hz. Android itself does not say. Voices
  /// that fell in between are left out.
  static const _women = {
    'iob', 'iog', 'sfg', 'tpf', //
    'gba', 'gbc', 'gbg', 'aua', 'auc',
  };
  static const _men = {
    'iol', 'iom', 'tpd', //
    'gbb', 'gbd', 'rjs', 'aub', 'aud',
  };

  /// Null when unknown.
  bool? get female {
    final code = RegExp('-x-([a-z]+)-').firstMatch(name)?.group(1);
    if (_women.contains(code)) return true;
    if (_men.contains(code)) return false;
    return null;
  }

  bool isFor(String accent) =>
      locale == accent || locale.startsWith('$accent-');

  /// Null for anything unreadable.
  static DeviceVoice? fromPlatform(Map<Object?, Object?> map) {
    final name = map['name'], locale = map['locale'];
    if (name is! String || locale is! String) return null;
    return DeviceVoice(
      name: name,
      locale: locale,
      needsNetwork: '${map['network_required']}' == '1',
      installed: !'${map['features']}'.contains('notInstalled'),
    );
  }
}

/// Usable voices for one accent, best for practice first.
///
/// Online voices are offered only where there is nothing offline: a
/// listening test must not stall on a weak connection.
List<DeviceVoice> voicesFor(String locale, List<DeviceVoice> all) {
  final matching = [
    for (final v in all)
      if (v.installed && v.isFor(locale)) v,
  ]..sort((a, b) => a.name.compareTo(b.name));
  final offline = [
    for (final v in matching)
      if (!v.needsNetwork) v,
  ];
  return offline.isEmpty ? matching : offline;
}

/// Gives every speaker in a script a voice of the right gender.
///
/// The learner's own choice for that accent comes first, then any voice of
/// the accent, then another accent; two speakers share a voice only when
/// there is no other. Null if some speaker cannot be voiced: a man's lines
/// in a woman's voice would make "What does the man say?" unanswerable.
Map<String, DeviceVoice>? castVoices(
  Map<String, VoiceSpec> speakers,
  List<DeviceVoice> all,
  String? Function(VoiceSpec) chosen,
) {
  const accents = ['en-US', 'en-GB', 'en-AU', 'en-CA'];
  final cast = <String, DeviceVoice>{};
  for (final MapEntry(key: id, value: spec) in speakers.entries) {
    final options = <DeviceVoice>[];
    for (final accent in {spec.locale, ...accents}) {
      final voices = voicesFor(accent, all);
      final pick = chosen(VoiceSpec(locale: accent, female: spec.female));
      final other = chosen(VoiceSpec(locale: accent, female: !spec.female));
      options.addAll(voices.where((v) => v.name == pick));
      options.addAll(
        voices.where((v) => v.female == spec.female && v.name != other),
      );
    }
    if (options.isEmpty) return null;
    cast[id] = options.firstWhere(
      (v) => !cast.values.contains(v),
      orElse: () => options.first,
    );
  }
  return cast;
}

/// Reads text aloud. An interface so screens can be tested without a phone.
abstract interface class Speech {
  Future<List<DeviceVoice>> voices();

  /// Completes when the line has been spoken. [speed] 1 is the engine's
  /// normal pace.
  Future<void> say(String text, DeviceVoice voice, {double speed = 1});
  Future<void> stop();

  /// Opens the system page where voices are downloaded. False if the phone
  /// has no such page.
  Future<bool> openSettings();

  /// Keeps the screen from switching off in the middle of a talk.
  Future<void> keepAwake(bool on);
}

/// Plays the script of one stimulus at a time.
class ScriptPlayer extends ChangeNotifier {
  ScriptPlayer(this._speech, this._chosen);

  final Speech _speech;
  final String? Function(VoiceSpec) _chosen;

  /// Goes up whenever playback is stopped or replaced, so a superseded
  /// script notices and does not carry on with its next line.
  int _run = 0;

  /// The stimulus being read.
  String? get playing => _playing;
  String? _playing;

  /// The phone cannot voice this script.
  bool get unavailable => _unavailable;
  bool _unavailable = false;

  final _heard = <String>{};
  bool hasHeard(String stimulusId) => _heard.contains(stimulusId);

  /// Leaves the screen on between scripts, until [stop].
  bool holdAwake = false;

  /// True if it was read to the end without interruption. [lead] is said
  /// first, by whoever speaks first.
  Future<bool> play(Stimulus stimulus, {String? lead}) async {
    final run = ++_run;
    _playing = stimulus.id;
    _unavailable = false;
    _heard.add(stimulus.id);
    notifyListeners();
    var finished = false;
    try {
      await _speech.stop();
      await _speech.keepAwake(true);
      final cast = castVoices(
        stimulus.speakers,
        await _speech.voices(),
        _chosen,
      );
      if (run != _run) return false;
      if (cast == null) {
        _unavailable = true;
      } else {
        if (lead != null) {
          await _speech.say(lead, cast.values.first);
          if (run != _run) return false;
          await Future<void>.delayed(const Duration(milliseconds: 1200));
          if (run != _run) return false;
        }
        for (final line in stimulus.script) {
          final text = line.isChoice && line.choiceIndex != null
              ? '${String.fromCharCode(65 + line.choiceIndex!)}. ${line.text}'
              : line.text;
          await _speech.say(text, cast[line.speakerId]!);
          if (run != _run) return false;
          await Future<void>.delayed(
            Duration(
              milliseconds: line.pauseAfterMs > 0 ? line.pauseAfterMs : 350,
            ),
          );
          if (run != _run) return false;
        }
        finished = true;
      }
    } on Object {
      if (run != _run) return false;
      _unavailable = true;
    }
    _playing = null;
    if (!holdAwake) _quiet(_speech.keepAwake(false));
    notifyListeners();
    return finished;
  }

  void stop() {
    if (_playing == null && !holdAwake) return;
    _halt();
    notifyListeners();
  }

  void _halt() {
    _run++;
    _playing = null;
    _quiet(_speech.stop());
    _quiet(_speech.keepAwake(false));
  }

  /// Nothing useful can be done if silencing the engine fails.
  static void _quiet(Future<void> work) => work.catchError((Object _) {});

  @override
  void dispose() {
    _halt();
    super.dispose();
  }
}

class DeviceSpeech implements Speech {
  final _tts = FlutterTts();

  @override
  Future<List<DeviceVoice>> voices() async {
    await _tts.awaitSpeakCompletion(true);
    final raw = await _tts.getVoices as List<Object?>? ?? const [];
    return [
      for (final map in raw)
        if (map is Map<Object?, Object?>) ?DeviceVoice.fromPlatform(map),
    ];
  }

  @override
  Future<void> say(String text, DeviceVoice voice, {double speed = 1}) async {
    await _tts.setVoice({'name': voice.name, 'locale': voice.locale});
    // The plugin maps 0.5 to normal speed on Android.
    await _tts.setSpeechRate(speed / 2);
    await _tts.speak(text);
  }

  @override
  Future<void> stop() async => _tts.stop();

  @override
  Future<bool> openSettings() async =>
      await const MethodChannel('toeic/speech')
          .invokeMethod<bool>('openSettings') ??
      false;

  @override
  Future<void> keepAwake(bool on) =>
      const MethodChannel('toeic/speech').invokeMethod<void>('keepAwake', on);
}
