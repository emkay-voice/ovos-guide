# Before you start

I got my first Mycroft because I wanted to make skills for it and see what it could do. The
first ones were small. One turned the volume up when the room got noisy. One read fairy
tales. One farted.

It surprised me how far you can get from there. The same few ideas that make a
speaker fart on command can teach a child to read or run a house. This book is about
those ideas.

## What this book is

It is a book to read from one end to the other, the way we did before everything became a
search result. It explains how OpenVoiceOS works and why it is built that way, and it gives
you something to try in almost every chapter.

It is **not** the reference. OVOS has a good one, and I won't repeat it:

| When you want | Look in |
|---|---|
| every setting, every plugin, every page of detail | [the technical manual](https://openvoiceos.github.io/beta-technical-manual/index/) |
| what the parts have promised each other | [the specifications](https://github.com/OpenVoiceOS/architecture) |
| how all the repos fit together | [OVOS Atlas](https://emkay.ai/atlas/) |
| a skill somebody already made | [OVOS Klondike Mercantile](https://emkay.ai/klondike/) |

Each chapter ends with *Look it up*, which sends you to the right pages. [Chapter 22](22-finding-your-way.md) is about
how to get the most out of all four.

## Who it is for

Nerds and half-nerds. You should be able to read a little Python, or be willing to
guess. You don't need to know anything about voice assistants. Part 1 has almost no code in it,
and you can stop there and still understand what your assistant is up to.

## Trying things

The examples run in [Emkay](https://emkay.ai), which is OpenVoiceOS in a web page. I make
it, so I am not neutral, but it has one property no other OVOS has: **you can try everything
within a few minutes, without installing anything and without buying a microphone.** What you learn is OVOS. Where Emkay does
something its own way, a box says so.

Open the book's own Emkay with [this link](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/universe/profile/ovos-guide.json),
on a computer. It tells you what it will do and asks first. Then it starts with a terminal
beside the face, and the experiments of every chapter waiting in `~/scripts`:

![Emkay started from the book's profile, with the terminal beside it](../images/profile.png)

It has its own storage, so an Emkay you already use is left alone. Nothing runs by itself. You
start a script like this, and look at it first if you like:

```
cat ~/scripts/01-journey.sh
sh ~/scripts/01-journey.sh
```

(For children, and for anybody who would rather begin with blocks and a farting robot, there is [a smaller book](https://emkay.ai/ovos-guide/mini/).)

If you have never used a terminal: you type a line, press Enter, and it answers. That is all. These will get you through the book:

| Type | And you get |
|---|---|
| `ls ~/scripts` | the list of experiments |
| `cat` and a file's name | what is in the file |
| `sh` and a file's name | the experiment, running |
| `xray "what time is it"` | the way a sentence went |
| `man xray` | an explanation, in plain words |

The arrow up brings back what you typed last, and Tab finishes a long name for you. You can't break anything. It is all inside the web page.

Each one ends by saying whether everything went as the book says. If it didn't, one of us is
wrong, and the script tells you how to send me what happened.

## Things that move

OVOS moves fast. This book follows the newest code, the **alpha** channel, because that is
where the names from the specifications are. Three things keep it honest:

- the code you see is taken from the repos, not typed in by hand
- the answers from the terminal are from a real run
- when the code under a paragraph changes, the paragraph is put on a list to be read again

Some of what I describe is still being decided. Those places have a box that begins with
**Moving ground**. [The last page](99-the-back-of-the-book.md) says which versions the book was
last read against.
