import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:toeic/data/app_store.dart';
import 'package:toeic/data/speech.dart';
import 'package:toeic/domain/test_pack.dart';
import 'package:toeic/ui/screens/voice_test_screen.dart';

import 'fake_speech.dart';

void main() {
  const us1 = DeviceVoice(name: 'us-1', locale: 'en-US');
  const us2 = DeviceVoice(name: 'us-2', locale: 'en-US');
  const gb = DeviceVoice(name: 'gb-1', locale: 'en-GB');
  const usNet = DeviceVoice(
    name: 'us-net',
    locale: 'en-US',
    needsNetwork: true,
  );
  const auNet = DeviceVoice(
    name: 'au-net',
    locale: 'en-AU',
    needsNetwork: true,
  );

  setUp(() => SharedPreferences.setMockInitialValues({}));

  test('platform voices are read, undownloaded ones marked', () {
    final voice = DeviceVoice.fromPlatform({
      'name': 'en-gb-x-a-network',
      'locale': 'en-GB',
      'network_required': '1',
      'features': 'x\ty',
    })!;
    expect(voice.needsNetwork, isTrue);
    final missing = DeviceVoice.fromPlatform({
      'name': 'a',
      'locale': 'en-GB',
      'features': 'x\tnotInstalled',
    })!;
    expect(missing.installed, isFalse);
    expect(voicesFor('en-GB', [missing]), isEmpty);
    expect(DeviceVoice.fromPlatform({'name': null}), isNull);
  });

  test('online voices appear only where nothing works offline', () {
    const all = [usNet, us2, us1, auNet, gb];
    expect(voicesFor('en-US', all), [us1, us2]);
    expect(voicesFor('en-AU', all), [auNet]);
    expect(voicesFor('en-CA', all), isEmpty);
  });

  test('a chosen voice is kept, and is never both genders', () async {
    const woman = VoiceSpec(locale: 'en-US', female: true);
    const man = VoiceSpec(locale: 'en-US', female: false);
    final store = await AppStore.load();
    await store.chooseVoice(woman, 'us-1');
    await store.chooseVoice(man, 'us-1');
    final again = await AppStore.load();
    expect(again.voiceFor(woman), isNull);
    expect(again.voiceFor(man), 'us-1');
  });

  DeviceVoice google(String locale, String code) => DeviceVoice(
    name: '${locale.toLowerCase()}-x-$code-local',
    locale: locale,
  );
  const usWoman = VoiceSpec(locale: 'en-US', female: true);
  const usMan = VoiceSpec(locale: 'en-US', female: false);
  const caWoman = VoiceSpec(locale: 'en-CA', female: true);

  test('speakers get their gender and accent, and differ from each other', () {
    final all = [
      google('en-US', 'iob'),
      google('en-US', 'iol'),
      google('en-US', 'sfg'),
      google('en-GB', 'gbb'),
    ];
    final cast = castVoices(
      {
        'a': usWoman,
        'b': caWoman, // No Canadian voices: another accent stands in.
        'c': const VoiceSpec(locale: 'en-GB', female: false),
      },
      all,
      (_) => null,
    )!;
    expect(cast['a']!.name, contains('iob'));
    expect(cast['b']!.name, contains('sfg'));
    expect(cast['c']!.name, contains('gbb'));
  });

  test("the learner's choice wins, also over what a voice is known to be", () {
    final all = [google('en-US', 'iob'), google('en-US', 'zzz')];
    String? chosen(VoiceSpec spec) =>
        spec.locale != 'en-US' ? null : all[spec.female ? 1 : 0].name;
    final cast = castVoices({'w': usWoman, 'm': usMan}, all, chosen)!;
    expect(cast['w']!.name, contains('zzz'));
    expect(cast['m']!.name, contains('iob'));
  });

  test('a man is never voiced by a woman', () {
    final women = [google('en-US', 'iob'), google('en-US', 'tpc')];
    expect(castVoices({'m': usMan}, women, (_) => null), isNull);
  });

  Future<FakeSpeech> open(WidgetTester tester, List<DeviceVoice> voices) async {
    tester.view.physicalSize = const Size(1080, 6000);
    tester.view.devicePixelRatio = 3;
    addTearDown(tester.view.reset);
    final speech = FakeSpeech(voices);
    final store = (await tester.runAsync(AppStore.load))!;
    await tester.pumpWidget(
      MaterialApp(
        home: VoiceTestScreen(store: store, speech: speech),
      ),
    );
    await tester.pumpAndSettle();
    return speech;
  }

  testWidgets('switching voice abandons the first script', (tester) async {
    final speech = await open(tester, [us1, us2]);
    expect(find.textContaining('không có giọng vùng này'), findsNWidgets(3));

    await tester.tap(find.text('us-1'));
    await tester.pump();
    speech.finishLine();
    await tester.pump(const Duration(seconds: 1));
    expect(speech.said.map((s) => s.$1), ['us-1', 'us-1']);

    await tester.tap(find.text('us-2'));
    await tester.pump(const Duration(seconds: 2));
    expect(speech.said.map((s) => s.$1), ['us-1', 'us-1', 'us-2']);

    // Tapping the voice that is playing stops it.
    await tester.tap(find.text('us-2'));
    await tester.pump(const Duration(seconds: 2));
    expect(speech.said, hasLength(3));
  });

  testWidgets('the conversation alternates the two chosen voices', (
    tester,
  ) async {
    final speech = await open(tester, [us1, gb]);
    await tester.tap(find.text('Nghe hai người nói'));
    await tester.pump();
    expect(speech.said, isEmpty);

    await tester.tap(find.text('Nữ').first);
    await tester.pump();
    await tester.tap(find.text('Nam').last);
    await tester.pump();
    await tester.tap(find.text('Nghe hai người nói'));
    await tester.pump();
    for (var i = 0; i < 4; i++) {
      speech.finishLine();
      await tester.pump(const Duration(seconds: 1));
    }
    expect(speech.said.map((s) => s.$1), ['us-1', 'gb-1', 'us-1', 'gb-1']);
    expect(find.text('Nghe hai người nói'), findsOneWidget);
  });

  testWidgets('voices still to download are pointed out', (tester) async {
    final speech = await open(tester, const [
      us1,
      DeviceVoice(name: 'gb', locale: 'en-GB', installed: false),
    ]);
    expect(find.textContaining('chưa tải về máy'), findsOneWidget);
    expect(find.textContaining('không có giọng vùng này'), findsNWidgets(2));
    await tester.tap(find.text('Tải thêm giọng'));
    await tester.pump();
    expect(speech.settings, 1);
  });

  testWidgets('a phone without voices says so', (tester) async {
    await open(tester, const []);
    expect(find.text('Thử lại'), findsOneWidget);
  });
}
