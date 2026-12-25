# 6. Where does it keep things?

> remember that the bicycle key is in the blue jar

*I'll remember that.*

Then I closed the tab. The computer that doesn't exist stopped not existing. All the memory, the whole stage set, went up in smoke.

I opened it again, and asked where the bicycle key was. It was in the blue jar.

So it must have been **somewhere** in the meantime. Where?

## Three notes

I did an experiment. I wrote the same note in three different places, and then I started Emkay again:

```
echo hello > ~/note.txt
echo hello > ~/.config/note.txt
echo hello > /tmp/note.txt
```

(In the book's Emkay, `sh ~/scripts/06-three-notes.sh` does it for you. Run it, start again, and run it once more.)

Only **one** of them was there afterwards. The middle one.

If you ask it what's attached where, you can see why:

```
$ mount
MEMFS on /                      – in memory
WORKERFS on /lib/emkay          – read-only
IDBFS on /home/…/.local         – kept in the browser
IDBFS on /home/…/.config        – kept in the browser
```

There are two rooms with a real floor: `.config` and `.local`. The rest is painted on a sheet. What you put there is gone the next time you start.

The two of them weren't picked by chance. They're the two places where 🟦 OVOS puts things that it wants to keep, on **every** device: settings in one, and what it's learned in the other. So we only had to put a floor in those two. Then every skill in the world remembers what it ought to, and not one of them has had to be changed.

:::word IndexedDB
A cupboard in your browser. Every web page has one of its own, and can't look in the others'. It stays there when you close the tab, until somebody empties it.
:::

## What's in the cupboard?

| | How much |
|---|---|
| what it's fetched: ears, voice, Python, the skills | 361 MB |
| **what it's become**: settings, notes, timers, what it's practised, what you've taught it | the rest, 46 MB |

(And of the 46, nearly all is what it's *practised*, so that it can guess what you mean. The settings were seven kilobytes. What I'd told it would fit on a postcard.)

The top line's not worth crying over. If it disappears, it's fetched again. The bottom one is the only copy there is.

And now comes the thing you really should know.

## Who empties the cupboard?

You do. When you *clear browsing data*, because somebody's told you that it's a good thing to do now and again.

Emkay's in there. The bicycle key's in there. The browser doesn't ask, because it doesn't know the difference between a cookie and a memory.

There are others, too. Some browsers tidy up by themselves if you haven't been by for a few weeks. If you open Emkay in a private window, the cupboard's thrown out with the window. And your phone's Emkay and your computer's have a cupboard **each**. They've never met.

So if it knows something you'd miss, then do one of these:

- ⚙ → **Backup & share** → *Save my whole Emkay*. You get a file. It's locked with a password that you think up yourself, and it's no use to anybody without it. (Not to you, either. Write it down.)
- **My Emkay**, which makes several Emkays remember the same things. That's in chapter 12.

## The good thing about cupboards

It sounds like a weakness, all this, and in a way it is. But turn it round.

There's no account. There isn't anybody who's got a list of what you've told it. If you'd like it all to be gone, you don't have to write to a company and ask nicely, and then trust them. **You clear the browser, and it's gone.** Really gone. There isn't a single copy anywhere.

It's the same thing, seen from two sides. *Nobody else has it* means that nobody can take it from you, and that nobody can give it back.

:::break Find the key
Teach Emkay something odd, with *remember that …*. Then find the file it's in. (You'll need the terminal, and this.)

```
grep -rl "blue jar" ~/.local ~/.config
```

I got five! Which one do you think it looks in when you ask? And what are the other four doing with it?
:::

## Look it up

[What it remembers, in the house book](https://emkay.ai/ovos-guide/house/05-what-it-remembers.html) ·
[My whole Emkay, in the manual](https://emkay.ai/manual/17-profiles.html#my-whole-emkay-moving-it-or-keeping-a-backup) ·
[IndexedDB](https://en.wikipedia.org/wiki/IndexedDB)
