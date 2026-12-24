# 15. Faces and screens

An assistant needs no screen. That is the first rule of this chapter, and the specification says so
too. Everything must work with your eyes closed.

After that, a screen is lovely.

## Say what, not how

The old way was for each skill to bring its own screen page, drawn in Qt. It looked good on the one device it was drawn
for. Then came another screen size, another toolkit, a terminal, a web page.

<!-- spec: gui-1.md#2.1 -->
The new way turns it round. The skill says *what* there is to show, and whoever owns the screen decides
how. There is a fixed set of templates, such as `SYSTEM_text`, `SYSTEM_list`, `SYSTEM_weather` and
`SYSTEM_timer`. The tea skill could show its countdown with only this:

```json
{"end_time": 1798130000, "label": "Green tea"}
```

A round watch can draw a ring. A television can draw huge numbers. A terminal can print a line. The skill
doesn't know, and shouldn't.

From a skill it is a call like `self.gui.show_text("Your tea is ready", "Tea")`.

> **How far is it?** Not all the way. The specification, OVOS-GUI-1, is still a draft, and the new screen
> service is only in the alpha channel. The [technical manual](https://openvoiceos.github.io/beta-technical-manual/gui-status/) is refreshingly
> honest about it. If you build something for others today, let the voice carry it and treat the screen as a bonus.

## A face isn't a page

A face is something else. It doesn't show you information. It shows you that somebody is home: that it heard
you, that it is thinking, that the joke was meant as a joke.

It also isn't tied to a screen. The Mark 1 had a face made of LEDs, and a robot has one made of motors.

Most of it comes for free. A face only has to listen to messages you already know:

<!-- spec: face-1.md#4.1 -->
| On the bus | The face |
|---|---|
| `ovos.listener.record.started` | listens |
| `ovos.utterance.handle` | thinks |
| `ovos.audio.output.started` | speaks |
| `ovos.listener.sleep` | sleeps |

No skill has done anything yet, and the face is already alive.

## Showing a feeling

Then there is what only the skill can know: that this answer is a lie. The fart skill looks away when it
denies everything. Today, in Emkay, that is this:

<!-- code: ovos-skill-fart/__init__.py#FartSkill._face -->
```python
def _face(self, steps: Steps):
    """Play expressions on the screen's face, one after the other.

    Sent just before the line it goes with. Nobody answers it, so without
    a face on the device nothing happens.
    """
    self.bus.emit(Message(FACE_MESSAGE, {
        "steps": [{"name": name, "seconds": seconds} for name, seconds in steps]}))
```

**Try it**, and keep an eye on Emkay beside the terminal:

```
sh ~/scripts/15-face.sh
```

`ovos.face.expression` is Emkay's own message. The proposal for all of OVOS calls it a **cue**, and has thought
harder about it:

<!-- spec: face-1.md#5.1 -->
<!-- spec: face-1.md#5.2 -->
```json
{
  "type": "ovos.face.cue",
  "data": {"expression": "skeptical", "gaze": "left", "duration_ms": 3000}
}
```

The good idea is the **fallbacks**. Not every face can look skeptical. Three LEDs can't. So each expression
says what to try instead: *skeptical*, or else *confused*, or else *thinking*, or else just *neutral*. A skill can use
the whole vocabulary, and the simplest face still reacts in the right direction.

<!-- draft: face-1.md -->
> **Moving ground.** OVOS-FACE-1 is proposed in [OpenVoiceOS/architecture#303](https://github.com/OpenVoiceOS/architecture/pull/303) and not agreed yet. Names and fields here can change before you read this. The idea behind them is steadier than the spelling.
<!-- /draft -->

> **In Emkay** the face listens for `ovos.face.expression` as I write this. When the proposal is agreed, it will
> understand the cue, and this page will be rewritten.

## A little goes a long way

Expressions are like exclamation marks. One look at the right moment makes an assistant feel like
someone. A face that pulls a grimace at every sentence is only tiring. Speak first, and let the face
add what the voice can't.

## Look it up

[Screens on OVOS](https://openvoiceos.github.io/beta-technical-manual/gui-status/) · [showing things from a skill](https://openvoiceos.github.io/beta-technical-manual/skill-gui/) ·
[OVOS-GUI-1](https://github.com/OpenVoiceOS/architecture/blob/dev/gui-1.md) · [the OVOS-FACE-1 proposal](https://github.com/OpenVoiceOS/architecture/pull/303) ·
[ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web)
