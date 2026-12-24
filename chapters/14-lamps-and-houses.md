# 14. Lamps and houses

In chapter 1 I promised you a lamp that glows while the assistant listens. Here it is.

## PHAL

The letters stand for *platform and hardware abstraction layer*, which is a big name for a simple thing: a
program that loads plugins which are **not** about talking. Volume buttons, Wi-Fi, LEDs, a fan, a
whole house.

<!-- code: guide:examples/lamp/ovos_phal_plugin_lamp/__init__.py#LampPlugin -->
```python
class LampPlugin(PHALPlugin):

    def __init__(self, bus=None, config=None):
        super().__init__(bus=bus, name="ovos-PHAL-plugin-lamp", config=config)
        self.lit = False
        self.bus.on(SpecMessage.LISTENER_RECORD_STARTED, self.on)
        self.bus.on(SpecMessage.LISTENER_RECORD_ENDED, self.off)

    def on(self, message=None):
        self.light(True)

    def off(self, message=None):
        self.light(False)

    def light(self, lit):
        """Here goes the wire to your lamp: a GPIO pin, a USB light, an LED ring."""
        self.lit = lit
        self.log.info("lamp %s", "on" if lit else "off")

    def shutdown(self):
        self.bus.remove(SpecMessage.LISTENER_RECORD_STARTED, self.on)
        self.bus.remove(SpecMessage.LISTENER_RECORD_ENDED, self.off)
        super().shutdown()
```

It listens for two messages. That is all. The listener doesn't know about the lamp, and if
you unplug it nothing else is affected. Where it says *here goes the wire*, you
put whatever your lamp needs.

Something else is worth noticing. The plugin asks for the *new* names of the messages, and it works on
an older OVOS that only sends the old ones. That is the translation from
[chapter 4](04-from-mycroft.md) at work.

## The evenings before the first word

There is something the neat drawings never show. For many people the hardest part of making a first skill had
nothing to do with skills.

You had an idea. To hear it, you needed an assistant, and to have one you needed hardware. It was sold out, or it cost too much, or it
came in the mail and didn't work. A microphone board for a Raspberry Pi sits on the pins, and the computer can't see
by itself what it is. Somebody has to find out *which* board it is, give it the *right driver*, and tell the sound system
to use it. Then comes a new kernel, and the driver is gone. The microphone hears nothing, or it hears the speaker, or
everything sounds like a bathroom.

That could take many days and evenings. It is a fine hobby, if it's the one you wanted. But a lot of good skills were
never made, because their maker was still looking for a sound card.

It has become much better, and it is worth knowing who does what:

- **PHAL plugins** take care of what is special about a device: its buttons, its lights, its fan. Somebody solved it once and
  put it in a package.
- **[ovos-i2csound](https://openvoiceos.github.io/beta-technical-manual/i2c-sound/)** asks a Raspberry Pi which sound board is sitting on it, and sets it up. It is part of the
  RaspOVOS image.
- **[ovos-installer](https://openvoiceos.github.io/beta-technical-manual/ovos-installer/)** recognises a Mark 1 or a Mark II and installs what they need. It is also honest: some
  boards still take work by hand.

My own answer went the other way. If you are only curious, or you want to test and write code, **you don't need hardware at
all**. You are holding a phone or sitting at a computer, and it has a microphone, a speaker and a screen that somebody
else has already made work. That is a good part of why Emkay runs in a browser.

So begin there. Buy the microphone when you have a skill you'd miss.

> **When you do buy something**, buy what others already have. An ordinary USB microphone and a small speaker are dull, and they
> work on nearly everything. Look up a board in the manual *before* you order it.

## From a lamp to a house

One lamp is easy. Houses are hard, and not because of the lamps. Yours has Hue in the living
room, IKEA in the kitchen, and something your brother-in-law put in the hall. Every one has its own app, its own
language and its own idea of what a lamp is.

If each skill had to know them all, there would never be a good skill for the home. So put *one* thing in
the middle that everybody asks:

- each **device** says what it is, where it is, and what it **can do**: be on or off, be dimmed, measure
  a temperature
- each make is a **plugin**, which translates between its own world and this one
- one **manager** holds them all and answers on the bus

Now a skill can say *a bit darker in the living room* without knowing whose lamps they are, how many there are, or
how bright they are right now.

In Emkay this has been running for a while, as
[ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home), with plugins for nine kinds of
hub. There the sentence is this message:
<!-- about: ovos-PHAL-plugin-home/SPEC.md#2. The bus contract -->

```json
{
  "type": "ovos.home.set",
  "data": {
    "target": {"rooms": ["home:living-room"], "kind": "light"},
    "change": {"brightness": -20}
  }
}
```

## Three questions that aren't about technology

You can build all of that in a week. Then come the questions that take longer.

**Which light is "the light"?** When you say "turn off the light" in the kitchen, you don't mean the
house. So an assistant has to know which room it stands in. And if it *doesn't* know, it must not guess.

**Who may open the door?** Anyone who can shout through a window can talk to your assistant. You can say that
locks and garage doors have no place in it at all. That is simple, and nobody can get it wrong. Or you can
say that a lock is a device like any other, and that the owner of the house decides who may use it. That is more
useful, and it asks more of the owner.

**Who is in charge?** If you already have [Home Assistant](https://openvoiceos.github.io/beta-technical-manual/home-assistant/), your rooms and names are
there. The assistant should borrow them and not start a list of its own. Two lists of the same house
are never the same for long.

## Two drafts on the table

All of OVOS should agree on this, and right now it is being worked out. There are two proposals, and they
answer those questions differently:

| | OVOS-HOME-1 | OVOS-IOT-1 |
|---|---|---|
| begins with | the home, meaning the place where OVOS and its devices belong, and its rooms | the device, wherever it is: a house, a car, a factory |
| a plugin is called | a brand | a device provider |
| turning down the lamps | `ovos.home.set` | `ovos.iot.device.command` |
| who works out what "the lamp over the table" is | the manager | the pipeline plugin that understood the sentence |
| locks | left out on purpose | in, and the owner makes the rules |

<!-- spec: home-1.md#1.1 -->
<!-- spec: home-1.md#2.1 -->
<!-- spec: home-1.md#4.3 -->
<!-- spec: home-1.md#5.1 -->
<!-- spec: iot-1.md#1.1 -->
<!-- spec: iot-1.md#2.1 -->
<!-- spec: iot-1.md#4.2 -->
<!-- spec: iot-1.md#6 -->

I wrote the first, and the second came as an answer to it. They agree on more than the table shows: one manager, plugins behind
it, devices that say what they can do, and no guessing about rooms. That part you can build on.

<!-- draft: home-1.md iot-1.md -->
> **Moving ground.** OVOS-HOME-1 is proposed in [OpenVoiceOS/architecture#312](https://github.com/OpenVoiceOS/architecture/pull/312) and not agreed yet. OVOS-IOT-1 is proposed in [andlo/architecture#1](https://github.com/andlo/architecture/pull/1) and not agreed yet. Names and fields here can change before you read this. The idea behind them is steadier than the spelling.
<!-- /draft -->

How such a thing gets settled is a story of its own, and it comes in [chapter 21](21-the-written-promises.md).

## Look it up

[PHAL](https://openvoiceos.github.io/beta-technical-manual/phal/) · [sound boards](https://openvoiceos.github.io/beta-technical-manual/i2c-sound/) · [building your own hardware](https://openvoiceos.github.io/beta-technical-manual/hardware-integrators/) · [writing a PHAL plugin](https://openvoiceos.github.io/beta-technical-manual/phal-authoring/) · [Home Assistant](https://openvoiceos.github.io/beta-technical-manual/home-assistant/) ·
[ovos-PHAL-plugin-home](https://github.com/emkay-voice/ovos-PHAL-plugin-home)
