# 12. Ears and a voice

Between you and the words there are four plugins, and it helps to know which one is having a bad day.

## The way in

1. **The microphone** gives a steady stream of small pieces of sound.
2. **The wake word** listens to all of them, all the time, for one thing only. It has to be tiny, because it
   never rests, and it always runs on the device.
3. **VAD**, voice activity detection, works out when you have stopped talking.
4. **STT**, speech to text, gets what was recorded in between, and gives back text.

When your assistant doesn't hear you, find out which. Doesn't it react at all? Then it is the wake word
or the microphone. Does it react, but cut you off? VAD. Does it hear something quite
different from what you said? STT.

The last one you can see. *What happened?* in Emkay, or `ovos-tui` on a device, shows you the text it
got. Very often a "stupid" assistant is a clever one that was told "turn off the bright" and did its
best.

## Where the listening happens

The wake word stays at home. What comes *after* it may not.

Good speech recognition is heavy. So OVOS lets you choose: a model on the device, a server of
your own in the cupboard, or one of the public servers that volunteers run for the project. The
public ones are there so a small device works from the first minute. They also mean that a
recording of what you said leaves the house.

Neither is wrong. Not *knowing* is. The setting is a single line in `mycroft.conf`, and you now
know where to look:

```json
{"stt": {"module": "…"}}
```

> **In Emkay** both the recognition and the voice are models running in the browser, and
> the x-ray's third box, *Left the house*, tells you for each sentence whether anything did.

## The way out

TTS is the same story backwards: text in, a sound file out. Two details are worth knowing.

**It is cached.** Say the same thing twice, and the second time there is no work to do. That is one
reason short fixed answers feel quick.

**It can tell the mouth what to do.** Some voices also return a list of mouth shapes and when
each one ends. The specification sends them as `ovos.audio.output.visemes`, and
[a face](15-faces-and-screens.md) can use them to move its lips in time.
<!-- spec: audio-out.md#5.4 -->

## Languages, again

A language works in OVOS when four things are there: skills that have its words, an STT that understands
it, a TTS that speaks it, and a wake word that people can say in it. The first one you can fix with an
evening and a text editor. The others take recordings, lots of them.

If you speak a small language, your voice is worth more than your code.

## Look it up

[The speech service](https://openvoiceos.github.io/beta-technical-manual/speech-service/) · [STT plugins](https://openvoiceos.github.io/beta-technical-manual/stt-plugins/) · [TTS plugins](https://openvoiceos.github.io/beta-technical-manual/tts-plugins/) ·
[wake words](https://openvoiceos.github.io/beta-technical-manual/wake-word-plugins/) · [the public servers](https://openvoiceos.github.io/beta-technical-manual/public-server-stack/) · [privacy](https://openvoiceos.github.io/beta-technical-manual/privacy-security/)
