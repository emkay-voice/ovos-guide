# 4. The small stand-ins

Ask Emkay how much memory it has:

```
$ python -c "import psutil; print(psutil.cpu_count(), psutil.virtual_memory())"
1 svmem(total=2147483648, available=1073741824, percent=50.0, used=…)
```

Two gigabytes, and exactly half of it is in use. That sounds reasonable.

Ask again tomorrow. It'll say the same. Ask on a phone, or on a machine as big as a wardrobe. *Two gigabytes, and half of it's in use.*

**It's a lie.** It's made up. We made it up.

## Why we lie

A browser won't tell you how much memory there is, or how busy the machine is. It thinks that's none of your business. But there are parts of OVOS that *ask* when they start up. They don't do much with the answer. But if they didn't get one, they'd fall over.

They usually ask somebody called `psutil`. It's one of those from the pavement in chapter 3, and it knows all about processors and memory. It can't live in a browser.

So we made a small one, who's got the same name and stands in the same place. When somebody asks how many processors there are, it says *one*. And how much memory: *two gigabytes, half of it's in use*. It's fifty lines long. It has no idea what it's talking about. And everybody goes away happy.

:::word shim
A thin piece of something you push in where there's a gap. If a table wobbles, you fold up a beer mat. In a program, it's a small stand-in that has the same name as the real one, and answers just enough for the others not to notice.
:::

## Good liars and honest ones

There are nine of them in there. They aren't all liars. Most of them do the real work, only in a simpler way.

One of them can tell how much two words are alike, so that you can say *"play Gasolin"* and get *Gasolin'*. The real one is written to be tremendously fast. Ours is much slower, and has no more to it than a page or two. If you ask it who it is, it owns up:

```
$ python -c "import rapidfuzz; print(rapidfuzz.__version__)"
3.0.0-emkay-shim
```

One of them is harder. It cuts sentences into the little pieces that the guesser from [the pipeline book](https://emkay.ai/ovos-guide/question/05-the-ones-who-learn.html) needs. If it cuts in the wrong place just once, everything after it's wrong, without anyone being able to see why. So that one's been checked against the real one.

And one doesn't do anything itself. It runs over to the page, where there's somebody else who can, and comes back with the answer.

🟥 All nine are only Emkay's. On a real device, you've got the real ones.

## Those we couldn't fake

Then there are the things that you simply can't do in there. They aren't slow or awkward. They're *impossible*. Try it:

```
$ python -c "import subprocess; subprocess.run(['ls'])"
OSError: emscripten does not support processes.
```

*Start another program for me.* No.

```
$ python -c "import socket; s = socket.socket(); s.listen()"
OSError: Not supported
```

*Open a door, so that others can call on me.* No.

And then there's the worst one, which is that Python can't do **two things at once** in there. OVOS does that all the time. *Wait four minutes, and then say that the tea's done. And in the meantime, listen.*

You could fix that in OVOS, by rewriting everything that waits. That'd be thousands of places. And then it wouldn't be OVOS any longer. It'd be something that resembled it, and every time OVOS changed something, we'd have to do it all over again.

So we did it the other way round. We left OVOS alone, and changed **what it means to wait**. When somebody in there says *start a thread*, they don't get Python's own. They get ours. It writes down what has to be done and when, and hands it to the browser, which happens to be very good at just that.

```
$ python -c "import threading; print(threading.Thread.start.__module__)"
emkay_mobile.browser
```

`threading` is one of Python's own, innermost parts. And there's a note on it that says *emkay*.

## A rule

There's a rule behind all this, and I think it's worth more than all the lines put together:

> **If something doesn't fit, then change the ground under it, and leave the thing alone.**

It's why Emkay gets everything that OVOS gets, on the same day. We haven't got a copy. We've got the real one, standing on a floor we've built.

:::break What would you say?
Here are three things that OVOS might ask for. You're the stand-in. What would you answer, so that nobody falls over, and so that you don't tell a lie that hurts anyone?

- *What's the name of the Wi-Fi?*
- *How much battery is left?*
- *Turn yourself off.*

(One of them, the browser can actually answer.)
:::

## Look it up

[How the browser differs from a device](https://emkay.ai/manual/03-emkay-in-a-browser.html#how-the-browser-differs-from-a-device) ·
[All nine stand-ins](https://github.com/emkay-voice/emkay/tree/main/py/emkay_mobile/shims) ·
[The one with the threads](https://github.com/emkay-voice/emkay/blob/main/py/emkay_mobile/browser.py)
