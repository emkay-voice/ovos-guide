# 4. From Mycroft to OVOS

You can use OVOS without knowing where it comes from. You can't read its code that way. Half of the
odd names in it are history.

## The short version

- **2015.** Mycroft AI puts an open voice assistant on Kickstarter, and people pay for it.
- **2016.** The code, `mycroft-core`, is opened to everyone.
- **2017.** The first device, the Mark 1, is released. It has two round eyes and a mouth of light.
- **2018.** A second Kickstarter, for the Mark II.
- **2020.** People from the community start a project of their own around `mycroft-core`. It
  becomes OpenVoiceOS.

Mycroft the company is gone now. OVOS went on, and is run by the people who use it.

One thing came with the move: **there is no company in the middle.** Mycroft had a server
that devices were paired with. OVOS has none, and there is no account. Your settings are a file on your
own disk.

## The traces

You will still meet these:

| You see | Because |
|---|---|
| `mycroft.conf` | the settings file kept its name, so nobody lost theirs |
| "Hey Mycroft" | still the wake word it comes with |
| `recognizer_loop:utterance` | the listener was once a class called `RecognizerLoop` |
| `enclosure.mouth…` | the Mark 1's box, whose mouth had to be told to move |

## Writing it down

For years the only description of how the parts talked was the code. If you wanted to make a
new listener, you read the old one and copied what it did, mistakes and all.

That has changed. OVOS now has
[written specifications](https://github.com/OpenVoiceOS/architecture), and they are **prescriptive**: when the
code and the specification disagree, the code is wrong. They have names like OVOS-MSG-1 (messages)
and OVOS-PIPELINE-1 (what happens to a sentence), and this book leans on them. Every one of them is
still marked *Draft*. They are being used and argued about at the same time, which is a
healthy way to write a standard.

There is a whole [chapter about them](21-the-written-promises.md) later on. For someone who writes a skill, they change little. For someone who writes a *part*, they
change everything. A new listener, a new screen or a whole new core can now be made from the paper
alone.

## Both names at once

The specifications gave the old messages new names, and you can't change a name on thousands
of devices on a Tuesday. So the bus client translates while the move is going on. Send one
name, and the other goes out too. These are all of them:

<!-- names -->
| In Mycroft's days | In the specification |
|---|---|
| `recognizer_loop:utterance` | `ovos.utterance.handle` |
| `speak` | `ovos.utterance.speak` |
| `recognizer_loop:audio_output_start` | `ovos.audio.output.started` |
| `recognizer_loop:audio_output_end` | `ovos.audio.output.ended` |
| `mycroft.mic.listen` | `ovos.mic.listen` |
| `speak:b64_audio` | `ovos.utterance.speak.b64` |
| `speak:b64_audio.response` | `ovos.audio.speech` |
| `mycroft.audio.queue` | `ovos.audio.queue` |
| `mycroft.audio.play_sound` | `ovos.audio.play_sound` |
| `mycroft.audio.speak.status` | `ovos.audio.is_speaking` |
| `mycroft.audio.speech.stop` | `ovos.audio.stop` |
| `recognizer_loop:record_begin` | `ovos.listener.record.started` |
| `recognizer_loop:record_end` | `ovos.listener.record.ended` |
| `recognizer_loop:sleep` | `ovos.listener.sleep` |
| `mycroft.awoken` | `ovos.listener.awoken` |
| `skill.stop.pong` | `ovos.stop.pong` |
| `mycroft.stop` | `ovos.stop` |
| `ovos.skills.fallback.register` | `ovos.fallback.register` |
| `ovos.skills.fallback.deregister` | `ovos.fallback.deregister` |
| `ovos.skills.fallback.ping` | `ovos.fallback.ping` |
| `ovos.skills.fallback.pong` | `ovos.fallback.pong` |
| `complete_intent_failure` | `ovos.intent.unmatched` |
| `detach_intent` | `ovos.intent.deregister` |
| `detach_skill` | `ovos.skill.deregister` |
| `mycroft.skill.enable_intent` | `ovos.intent.enable` |
| `mycroft.skill.disable_intent` | `ovos.intent.disable` |
<!-- /names -->

In a new skill, use the names on the right. In an old one you needn't hurry.

> **In Emkay** some parts still send the old names, for a dull and good reason: the *stable*
> channel doesn't have the translation yet, and our plugins must work there too. They listen for both
> and will move when stable has caught up.

## Look it up

[The timeline](https://openvoiceos.github.io/beta-technical-manual/timeline/) · [coming from Mycroft](https://openvoiceos.github.io/beta-technical-manual/coming-from-mycroft/) · [moving a Mycroft skill](https://openvoiceos.github.io/beta-technical-manual/migrating-from-mycroft/) ·
[the name migration](https://openvoiceos.github.io/beta-technical-manual/bus-namespace-migration/) · [the specifications](https://openvoiceos.github.io/beta-technical-manual/architecture-specs/)
