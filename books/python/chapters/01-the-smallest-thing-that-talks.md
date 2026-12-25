# 1. The smallest thing that talks

Here's a whole program:

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak("There is cake.")
```

It's a skill. If you ask *is there any cake left?*, it says **There is cake.** It's always right, except when it isn't.

If that looks like cat-on-a-keyboard to you, this is the right book. In a minute you'll have changed it. In about ten chapters, you'll be able to open a skill that somebody else has made, find the place where it says something silly, and mend it.

That's all we're going to do. **This isn't a Python course.** There are plenty of those, and good ones too. They begin with sums, and after a hundred pages you've got a program that can add up. This book begins with something that *talks*, and only takes the Python we happen to trip over.

## You can already say it in blocks

If you've made something in [Emkay Blocks](https://blocks.emkay.ai), you've made this skill already. It looks like this there:

> **When someone says** *is there any cake left*
>
> &nbsp;&nbsp;&nbsp;&nbsp;**say** *There is cake.*

Two blocks. One with *when*, and one inside it with *say*.

Now look at the bottom three lines of the program again, and don't look at the rest:

```python
    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak("There is cake.")
```

- The first line is **when someone says**. The sentences themselves aren't here. They're in a little file of their own, called `cake.intent`, with one on each line.
- The second one gives the thing a **name**, so that the others know what to call it. This one's called `handle_cake`.
- The third one is **say**.

And do you see that the last line is pushed in a bit? In Blocks, *say* sits **inside** *when*. Here, that's what the empty space is for. It isn't there to look nice. It *means* something, and the next chapter's about that.

## And the rest?

The top half is the packing.

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill
```

*Fetch two things from the shelf.* Somebody has made something called `intent_handler`, and something called `OVOSSkill`, and we'd like to use them. (Chapter 4.)

```python
class CakeSkill(OVOSSkill):
```

*Here's a skill. It's called CakeSkill, and it can do everything that an ordinary skill can do.* All that we haven't written, such as how you actually make a sound, it has from there. (Chapter 9.)

You don't have to understand it yet. You really don't. Plenty of people make skills for years, and still copy those three lines from the last one they made.

:::word program
A list of what's going to happen, written so precisely that somebody can do it who doesn't understand a thing. *Python* is one of the languages you can write it in. It's named after some comedians, and not after the snake.
:::

## Try it

:::try
Start [the book's Emkay](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/python/profile/just-enough-python.json). It has a terminal, which is a window where you write instead of clicking. Type this, and press Enter:

```
bash ~/scripts/01-cake.sh
```

It writes the skill in your home folder, starts it, and asks if there's any cake left. Turn up the sound.
:::

Then **open** it:

```
nano ~/cake/ovos_skill_cake/__init__.py
```

There are the nine lines. (Yes, the file really is called that, with two underscores on each side. It's Python for *begin here*.) Go down to the last one with the arrow keys, and change what's between the quotation marks. Only that. Leave the marks alone.

```python
        self.speak("Your brother has eaten it.")
```

Save with **Ctrl+O** and Enter, and get out with **Ctrl+X**. Then start it again:

```
emkay skills load ~/cake
xray "is there any cake left"
```

And there it was. You've changed a Python program, and it answered you out loud.

:::break Break it
It isn't dangerous. It's your own copy, and if it all goes wrong, you just run `01-cake.sh` once more, and you've got a fresh one.

So do it on purpose. Open it again, and **take away the last quotation mark**. Save, and load it.

What does it say? Can you find a number in there? What's on the line with that number?
:::

That was the most important thing in this chapter. Not the cake. That you've now seen an error, and that you made it yourself, and nothing happened. The people who are good at this don't make fewer of them than you do. **They've just stopped being frightened of them.**

## Look it up

[Your first skill, with blocks](https://emkay.ai/ovos-guide/mini/02-your-first-skill.html) ·
[A skill in twenty lines, in the big book](https://emkay.ai/ovos-guide/universe/05-a-skill-in-twenty-lines.html) ·
[Python's own tutorial, if you'd like the whole course](https://docs.python.org/3/tutorial/)
