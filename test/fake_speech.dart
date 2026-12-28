import 'dart:async';

import 'package:toeic/data/speech.dart';

/// Finishes a line only when told to, as a real engine does.
class FakeSpeech implements Speech {
  FakeSpeech(this._voices);

  final List<DeviceVoice> _voices;
  final said = <(String, String)>[];
  int stops = 0;
  int settings = 0;

  @override
  Future<bool> openSettings() async {
    settings++;
    return true;
  }

  Completer<void>? _line;

  @override
  Future<List<DeviceVoice>> voices() async => _voices;

  @override
  Future<void> say(String text, DeviceVoice voice, {double speed = 1}) {
    said.add((voice.name, text));
    return (_line = Completer<void>()).future;
  }

  void finishLine() => _line!.complete();

  @override
  Future<void> stop() async {
    stops++;
    if (_line case final line? when !line.isCompleted) line.complete();
  }

  bool awake = false;

  @override
  Future<void> keepAwake(bool on) async => awake = on;
}
