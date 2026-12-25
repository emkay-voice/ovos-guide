# 2. A whole computer in a tab

A browser is a suspicious thing. It has to be.

It runs whatever it's handed. You press a link, and a stranger's program starts on your computer. So it's been put in a cage. It can't look at your files. It can't start other programs. It can't get out on your network and rummage about. It can draw on its own small piece of the screen, and it can fetch things if they'll let it, and that's more or less that.

And it only speaks **one** language, JavaScript.

OpenVoiceOS is written in another one, Python. And it does *all* the things that you're not allowed to do in the cage. It starts programs, it reads files, it talks to the hardware.

So it can't be done. That's what anybody sensible would have said.

## The trick

Python is itself a program. Somebody wrote it, in a very old language called C. And there's a machine that can turn C into something a browser *can* run. It's called **WebAssembly**, and it's a kind of building brick, so small and simple that every browser knows it.

So some patient people took all of Python and fed it through that machine. Out came a Python that lives in a web page. It's called [Pyodide](https://pyodide.org), and it's one of the things in the pipes from the next chapter that I'm most grateful for.

Ask Emkay's terminal what machine it's on, and it tells you straight out:

```
$ uname -a
Emscripten app 5.0.3 … wasm32 Emkay
```

On your own computer it says something like *Linux* and *x86_64* there. This one says `wasm32`. **It's a computer that doesn't exist.**

:::word WebAssembly
A tiny, imaginary computer that all browsers have agreed on. Nobody's ever built one. But since they all pretend in precisely the same way, you can make programs for it.
:::

## With rooms and everything

It's a thorough bit of pretending. Have a look round:

```
$ ls /
dev   etc   home  lib   opt   proc  tmp   usr
$ whoami
emkay
$ hostname
app
$ cat /etc/os-release
NAME=Emkay
VERSION="0.1.0 (build 704)"
ID_LIKE=ovos
```

If you've ever seen a Linux machine from the inside, you'll recognise it. There's a home folder. There's somewhere for the settings. There's even somebody who's logged in.

There isn't one single file of it on your disk under that name. It's a stage set. But a skill that opens the door marked `/home` and walks in will find a home. **It doesn't have to know that it's a theatre.** That's the whole point.

🟥 The stage set is only Emkay's. 🟦 The actors are ordinary OVOS, and they haven't been told.

## In the back room

There's one more trick, and it's the reason why the face can blink while it's thinking.

A web page can only do one thing at a time. If it were busy working out what you meant, then it couldn't draw. The eyes would freeze, and you'd think that it had died.

So Python doesn't live in the page. It lives in a **worker**, a back room with a hatch in the wall. The page has the face, the microphone, the speaker and the buttons. The worker has the head. And they put notes through the hatch: *she said "what time is it"*. *Say this out loud.* *Look surprised.*

It's quite like OVOS itself, by the way. There, all the parts also sit in separate rooms and send notes to each other. In OVOS it's called [the bus](https://emkay.ai/ovos-guide/universe/02-the-bus.html).

## What does it weigh?

I measured, after I'd started it and it had said its first sentence. It took up **407 megabytes** on the disk. That's around an hour of film.

By far the most of it is ears and a voice. The part that *understands* you is small, next to the part that *hears* you.

And how much memory does it have? You'd think that it could just ask. We'll come to that in chapter 4, because the answer's the funniest thing in the whole book.

:::try
If you've got the terminal turned on, go for a walk. `ls` shows what's in a room, and `cd` goes into one:

```
ls /
cd /opt/emkay/skills
ls
cat /etc/os-release
```

You can't break it. And if you did, you'd just have to reload the page. That isn't a thing you can say about many computers.
:::

## Look it up

[Pyodide](https://pyodide.org) ·
[WebAssembly](https://en.wikipedia.org/wiki/WebAssembly) ·
[The bus, in the big book](https://emkay.ai/ovos-guide/universe/02-the-bus.html) ·
[White text on black, in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/08-white-text-on-black.html)
