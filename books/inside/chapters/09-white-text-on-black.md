# 9. White text on black

We've used it several times by now, and I haven't introduced it properly.

![Emkay Terminal: white and coloured text on black, with commands typed in and answers underneath.](../images/terminal.png)

It's called a **terminal**, and it's how people talked to computers before there were pictures on them. You write a line, and you get an answer. There's nothing to press, and nothing telling you what's possible. It's a bit like standing in front of somebody who knows everything and never says anything first.

You turn it on under ⚙ → **Emkay Dev**. Or you take [the book's own Emkay](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/inside/profile/whats-inside.json), where it's already open, with a few small scripts from this book inside.

## It's another costume

You'll have guessed it. There isn't really a Linux in there. When you write `ls`, there's no `ls` that starts up, because nobody can start programs. We found that out in chapter 4.

So somebody has sat down and written `ls` again, in Python. And `cat`, and `grep`, and `head`, and all the others. When you press Enter, it looks up the word in a list and does **what the real one would have done**.

They don't know everything that the real ones know. But what they do know, they do in the same way. That was the point. What your fingers learn here, they'll still know when you're sitting in front of a real one.

And it's green 🟩, which I got wrong at first, as I owned up to in chapter 3. You can run it on a real device as well, where it stands beside the real commands.

## The four that are worth knowing

```
ovos-say-to "tell me a joke"
```
Say something to Emkay without opening your mouth. It goes the same way as if you'd *said* it, apart from the ears.

```
ovos-speak "Dinner's ready"
```
The other way round: make it say something. Out loud.

```
ovos-config get listener.wake_word
```
Look something up in the settings. (`set` changes it.)

```
ologs -f
```
The log. Everything that all the parts mutter while they work. Leave it running, ask about something, and see it pour down. Ctrl+C stops it.

The first three are OVOS' own words. On a small box on the shelf, you'd write the same.

:::hood A manual in plain words
If you've been told that computers' manuals are unreadable, then you're right. The ones in here have been written again:

```
man grep
```

It tells you what it's for, before it tells you how. And if you just write `help`, you get the whole list, with one line for each.
:::

## Writing it down

There's a thing you find out quickly in a terminal: that you're writing the same thing again and again.

So write it in a file instead. One line for each thing you'd have typed:

```
# my first script
ovos-speak "Good morning"
sleep 2
ovos-say-to "what time is it"
```

Put it in `~/scripts/hello.sh` (in the book's Emkay, it's there already), and run it:

```
sh ~/scripts/hello.sh
```

It says good morning. It waits a moment. It asks itself what time it is, and answers.

**That's a program.** You've written one. You might not have noticed, since nobody shouted *now we're going to program!* There's nothing more to it: something you'd have done yourself, written down so that somebody else can do it.

:::word script
A list of things to be done, from the top down. It's the same word as in the theatre. The actors don't have to work out what to say. It's written down.
:::

## The strangest one

```
emkay replay -n 3
```

It gives you the last three things you said to it, **as a script**.

It was made for those who find a mistake. *"I said something, and then I said something else, and then it answered wrong."* Nobody can use that for much. But three lines that do *precisely the same thing over again*, on somebody else's machine, on the other side of the world? They'll love you for that.

:::break Make something of it
What could you put in a script that you'd really use? Here are a few to begin with:

- one that says good night, and asks for tomorrow's weather
- one that asks the same question in five different ways, and shows you who took it each time (`xray`)
- one that tells a joke, waits, and says *"sorry"*

`nano ~/scripts/mine.sh` opens a place to write. And **stop, before you close the tab**: `~/scripts` isn't one of the two rooms with a real floor. I lost one that way. If you've made something you're fond of, then put it somewhere that is:

```
cp ~/scripts/mine.sh ~/.config/
```

Or write `download ~/scripts/mine.sh`, and you'll have it on your own computer.
:::

## Look it up

[The book's own Emkay, with the terminal open](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/inside/profile/whats-inside.json) ·
[The terminal, in the manual](https://emkay.ai/manual/16-terminal.html) ·
[White text on black, in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/08-white-text-on-black.html)
