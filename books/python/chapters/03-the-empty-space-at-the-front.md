# 3. The empty space at the front

Here are two programs. Have a good look at them.

```python skill
cakes = 3
if cakes == 0:
    self.speak("There is no cake.")
    self.speak("I am sorry.")
```

```python skill
cakes = 3
if cakes == 0:
    self.speak("There is no cake.")
self.speak("I am sorry.")
```

There are three cakes. What does each of them say?

The first one says nothing. There's cake, so there's nothing to be sorry about. The second one says ***I am sorry.*** For no reason. There are three cakes, and it's standing there apologising.

The only difference between them is **four spaces**.

## It's the box

In Blocks, you can *see* what's inside what. The *if* block has got a mouth, and what you put in the mouth belongs to it.

Python hasn't got a mouth. It's got the empty space. What's pushed in belongs to the line above. When you go back out again, you're outside the box.

> **if** there are no cakes
>
> &nbsp;&nbsp;&nbsp;&nbsp;say *There is no cake.*
>
> &nbsp;&nbsp;&nbsp;&nbsp;say *I am sorry.*

That's why there's a colon at the end of the line above. It says: ***now it comes.*** Colon, new line, four spaces in. They always go together: after `if`, after `for`, after `def`, after `class`.

:::word indentation
The empty space at the start of a line. In most other languages it's only there so that people can read it. In Python it's a part of what you're *saying*.
:::

## Boxes in boxes

There were two boxes in the cake skill already:

```python read
class CakeSkill(OVOSSkill):

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak("There is cake.")
```

Four spaces in: *this belongs to the skill*. Eight in: *this belongs to handle_cake, which belongs to the skill*.

So what if you want it to do two things? You write a line more, right under the last one and just as far in:

```python skill
        self.speak("There is cake.")
        self.speak("And tea.")
```

And if it's only gone in *half* way?

```python skill
        self.speak("There is cake.")
    self.speak("And tea.")
```

Then it isn't in `handle_cake` any longer. It belongs to the skill itself, and is done at once, when the skill's being put together. There's nobody there yet who can speak:

```text says
Failed to load skill: ovos-skill-cake.guide (name 'self' is not defined)
```

An odd answer to a missing tab, isn't it? *self isn't defined.* But it's right. If you get that one at a place where it's *obviously* defined, look at the space at the front.

## The one that disappears

This is the worst one. I wanted to give the skill one more thing it could do. I put it at the bottom:

```python skill
    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak("There is cake.")

        @intent_handler("eat.intent")
        def handle_eat(self, message):
            self.speak("Yum.")
```

It starts. No complaints. It says `1 intents`, and I'd made *two*. When I said *eat a cake*, it didn't know what I was talking about.

The second one's got in **inside** the first. It's in the wrong box. I'd have to push it out four spaces.

I tried pushing it *all* the way out, too. The same thing: `1 intents`. Then it isn't in the skill at all, it's lying on the floor next to it.

**Count.** How many do you think it should say? What does it say? It's the quickest check there is.

## Tabs

There's a key on the keyboard that makes a big space in one go. It looks just like four spaces. It isn't.

```text says
__init__.py, line 10: inconsistent use of tabs and spaces in indentation
```

*You've mixed two kinds of nothing.* It's the only place I know where you can get told off for that.

A proper code editor fixes it by itself: when you press the tab key, it puts in four spaces. In `nano`, just use the space bar.

:::try
This puts the first of the two programs in the cake skill:

```text terminal
bash ~/scripts/03-space.sh
```

It says nothing, just as it should. Now open it:

```text terminal
nano ~/cake/ovos_skill_cake/__init__.py
```

Take away four spaces in front of the last line. Save, load, and ask again.

```text terminal
emkay skills load ~/cake
xray "is there any cake left"
```
:::

:::break How far in?
Write this in Python, with the right number of spaces. There are two answers, and both of them work. What's the difference?

> *If there's no cake, say "no cake". Say "but there is tea".*
:::

## Look it up

[Why does Python use indentation? (Python's own answer)](https://docs.python.org/3/faq/design.html#why-does-python-use-indentation-for-grouping-of-statements) ·
[Emkay asks you, in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/04-emkay-asks-you.html)
