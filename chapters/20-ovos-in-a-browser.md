# 20. OVOS in a browser

This chapter is about Emkay itself. It isn't here to sell it to you. It is here because the best
way to find out how well something is built is to take it somewhere it was never meant to go.

## Everything that isn't there

OVOS expects a Linux computer. A web page has:

- no files, and nowhere to put them
- no way to start another program, so no four programs from chapter 1
- no server sockets, so no bus either
- Python with only a single thread
- no permission to talk to most of the internet

By rights it shouldn't work. [Pyodide](https://pyodide.org) gives you a Python in the browser, and
after that you are on your own.

## What had to change, and what didn't

| OVOS has | Emkay has |
|---|---|
| a bus over a websocket | the same messages, delivered inside one program |
| `ovos-dinkum-listener` | a small listener of its own, fed by the page's microphone |
| `ovos-audio` | the same, but the page plays the sound |
| **ovos-core** | **ovos-core** |
| **the skills** | **the skills** |

The last two lines are the point of the whole chapter. They are the same packages you install on a Raspberry Pi.

Nobody at OVOS planned for this. It works because ovos-core never *calls* the listener. It only waits for
`ovos.utterance.handle`. So the listener could be replaced by something completely different, and nothing on the inside noticed.

The in-process bus wasn't even something I made. OVOS has one for its tests. It turned out to be
good enough to live in.

## What hurt

**Waiting.** With one thread, a skill that waits stops the face, the sound, everything.
Newer browsers can suspend Python and come back to it, and that saved `get_response`. Older ones
can't.

**The network.** A web page may only ask servers that have said it is all right. Many good services never
have, so some skills can't work there. A handful are left out for that reason.

**Size.** A speech model that is nothing for a PC is a lot for a phone. There is a lighter Emkay for
small devices.

## What it says about OVOS

Three rules for a part you would like to survive somewhere strange:

1. **Talk in messages.** Every place that did, moved without a scratch.
2. **Ask the framework.** `self.schedule_event` could be moved. A skill's own thread with a `sleep` in it couldn't.
3. **Don't assume you have company.** No screen, no internet, no other skills. If you manage
   without, you will manage anywhere.

They are good rules on a Raspberry Pi, too. The browser is just less forgiving about them.

## Look it up

[Emkay in a browser](https://emkay.ai/manual/03-emkay-in-a-browser.html) · [the code](https://github.com/emkay-voice/emkay) ·
[putting OVOS together your own way](https://openvoiceos.github.io/beta-technical-manual/composable-deployments/) · [what a skill needs to run](https://openvoiceos.github.io/beta-technical-manual/skill-runtime-requirements/)
