# 1. Where are we?

Before we start, you ought to know where you are. Otherwise you'll be standing there with a piece of code in your hand, wondering where to put it.

This book is about a program that **talks**. You ask, *is there any cake left?*, and somebody answers. So there are two things we need: somebody who can answer, and a place to write what the answer should be.

You'll get both with one click.

## Somebody who can answer

It's called **Emkay**. It's a voice assistant, the kind you can ask what time it is. This one runs in your browser, so there's nothing to install, and you don't need an account.

What it knows how to do is split up into **skills**. The clock is a skill. The jokes are one. They're made by different people, and each one only knows about its own.

And here's what nobody tells you: **a skill is a folder with some files in it.** Text files. You can open them, read them and change them. There isn't anything behind them.

The one we're going to make is about cake, and it looks like this:

```text read
cake/
    pyproject.toml               a label: what's it called, what does it need?
    ovos_skill_cake/
        __init__.py              what it does. This is the Python
        locale/en-US/
            cake.intent          what you can say to it
```

We'll nearly always be in the same file, the one called `__init__.py`. (Two underscores on each side. It's Python for *begin here*.)

When Emkay starts a skill, it reads that file from the top and does what it says. That's all that *running a program* means: somebody's reading, and doing as they're told.

## The book's own Emkay

There's an Emkay that goes with this book. **[Open it here](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/python/profile/just-enough-python.json)**, and leave it in a tab beside the book.

First, it tells you what it's going to do, and you say yes. If you've got an Emkay already, it won't be touched: this one has a cupboard of its own. The first time takes a minute or so. It looks like this:

![The book's Emkay. On the left the terminal, with the file __init__.py open in it, marked 1 and 2. On the right Emkay, who is saying There is cake, marked 3.](../images/where.png "full")

1. On the left, the **terminal**. That's a place where you write to the computer instead of pointing at things. You write one line, press Enter, and it does it.
2. Right now a **file** is open in the terminal. You can see its name at the top. When you close it, you're back to writing lines.
3. On the right, **Emkay**. This is where you hear whether it worked.

(On a phone there isn't room for all that. Borrow something with a keyboard.)

## Once round

You'll do the same four things again and again in this book. Let's go round once now, slowly. Afterwards it's only four words: **change, save, load, ask.**

**First, we need a cake.** Click in the terminal, write this, and press Enter:

```text terminal
bash ~/scripts/02-cake.sh
```

What did you just do? `02-cake.sh` is a **script**: a file with lines for the terminal, which it does one after another, so that you don't have to write them yourself. `bash` means *do what it says in there*. The squiggle, `~`, is short for *my home folder*.

This one wrote the files you saw above into the folder `~/cake`, and got Emkay to load them. Then it asked if there was any cake.

**Change.** Open the file:

```text terminal
nano ~/cake/ovos_skill_cake/__init__.py
```

`nano` is a small text editor inside the terminal. You get about in it with the arrow keys. Go down to the last line and change `There is cake.` to something else. Leave the quotation marks alone.

**Save.** Hold down Ctrl and press S. Then Ctrl and X, to get out.

**Load.** You've changed the file, but Emkay read it a while ago and doesn't know that. Tell it to read it again:

```text terminal
emkay skills load ~/cake
```

**Ask.** You can say it out loud, *Hey Emkay, is there any cake left?* Or you can write it:

```text terminal
xray "is there any cake left"
```

`xray` asks for you, and shows you at the same time who took the question, what they answered, and whether anything went wrong. That's why we nearly always use that one.

Did it say what you wrote? **Then you know where we are.** You can stop wondering about that for the rest of the book.

:::warn If you close the tab
The cake is gone when you close the tab or reload the page. It's a place to play, and it's tidied up afterwards. The scripts are always there, so you can start again at any chapter. If you've made something you'd like to keep, write `download ~/cake/ovos_skill_cake/__init__.py`, and you'll have it on your own computer.
:::

## Where does this piece go?

There's a small mark above every piece of code in this book. It tells you where it belongs:

| | |
|---|---|
| 📄 **In the skill** | Something to write in `~/cake/ovos_skill_cake/__init__.py`. Then *save, load, ask*. |
| ⌨️ **In the terminal** | Write it in the terminal, and press Enter after each line. |
| 🐍 **At Python's prompt** | Write `python` in the terminal first. Then you can talk to Python directly. (Chapter 5.) |
| 💬 **What you get back** | You don't have to write this. It's the computer's answer. |
| 👀 **Just to look at** | You don't have to do anything. |

And nearly every chapter has a green box called **Try it**, with a script that puts that chapter's skill in `~/cake`, so that you don't have to write it all yourself. If there was a cake there already, it's moved to `~/cake-before`.

## Do you come from Blocks?

If you've made skills in [Emkay Blocks](https://blocks.emkay.ai), I've got some news for you: **you've written Python already.** You just haven't seen it.

Here's the cake skill, made of blocks. Press **The code**, up on the right:

![Emkay Blocks. On the left, When someone says is there any cake left, do say There is cake. On the right, under The code, the same skill as Python.](../images/blocks-code.png "full")

That's it on the right. It's the same skill, and it's very nearly the same nine lines that you've just had open in the terminal. Blocks writes them for you while you move the blocks around.

You can also ask a single block. Right-click it and choose **Show its Python**.

There are two good reasons for reading on. One is that you want to understand what's on the right. The other is that some day you'll be missing a block that doesn't exist, and then you can **make it yourself**. We'll do that in chapter 11. Until then, look out for boxes with a 🧩: they tell you what the thing is called where you come from.

:::blocks
You can have Blocks open instead of the terminal, if you prefer. Build what the chapter's about, press *The code*, and compare.
:::

## Look it up

[The book's own Emkay](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/python/profile/just-enough-python.json) ·
[Emkay Blocks](https://blocks.emkay.ai) ·
[The terminal, in the manual](https://emkay.ai/manual/16-terminal.html) ·
[White text on black, in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/08-white-text-on-black.html)
