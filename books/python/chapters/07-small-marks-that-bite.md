# 7. Small marks that bite

Nearly all the errors you make in the first year are one mark long.

It isn't the difficult things that go wrong. It's a comma. It's a colon you forgot. You sit there and stare at it, and it looks **completely right**, and it's getting late.

So I've done something nice for you. I took the cake skill, and I broke it in seventeen ways, one at a time, and wrote down what happened each time. This is my collection.

## Two marks that look alike

In Python, text has to have marks round it, so that it can be told from everything else. You can choose between two kinds:

```python skill
self.speak("There is cake.")
self.speak('There is cake.')
```

It's quite the same. There's no difference at all. **But you've got to end with the one you began with.** This doesn't work:

```python skill
self.speak("There is cake.')
```

```text says
__init__.py, line 9: unterminated string literal
    self.speak("There is cake.')
               ^
```

*Unterminated* means that it was never finished. Python saw the first `"`, and went off to look for the next one. It never came. The `'` at the end? It took that for a part of the sentence.

So why are there two? Because of this:

```python skill
self.speak('There's cake.')
```

```text says
__init__.py, line 9: unterminated string literal
    self.speak('There's cake.')
                             ^
```

There's an apostrophe in *There's*. Python thinks that the text ends there, after *There*. And what's `s cake.` supposed to be?

Then it's good to have the other one:

```python skill
self.speak("There's cake.")
```

**My rule:** always use `"`. People say *don't* and *it's* all day long, and then you never have to think about it.

:::word string
What Python calls a bit of text. It has nothing to do with string. (Well, it does: letters on a string, like beads.) `"There is cake."` is a string. So is `"6"`. But `6` is a number, and that makes a difference, as you'll see in a moment.
:::

## The ones that are too beautiful

Look closely at these two:

```python skill
self.speak("There is cake.")
self.speak(“There is cake.”)
```

The second one doesn't work. The marks **lean**.

```text says
__init__.py, line 9: invalid character '“' (U+201C)
```

You'll never get those by typing them in a code editor. You get them when you copy something from a web page, or from a document, or from a message where somebody's phone has been *helpful*. This is the meanest one in the collection, because you can hardly see it.

If you've copied something, and it's complaining about an *invalid character*: take away all the marks, and type them again yourself.

## Something's missing

| I forgot | It says | |
|---|---|---|
| the colon: `def handle_cake(self, message)` | `expected ':'` | It couldn't be clearer. |
| the last bracket: `self.speak("There is cake."` | `'(' was never closed` | That one's nice too. |
| the space at the front | `expected an indented block after function definition on line 8` | *You said there'd be something in here. Where is it?* |
| … or put one too many | `unexpected indent` | *Why's this pushed in?* |

Look at what they say. They're **good**! If you've heard that Python gives you strange messages, it was probably somebody who learned it ten years ago.

One of them does have a trick, though. When it's a **bracket** that's missing, Python often doesn't notice until further down. So if it points at a line where there's nothing wrong: look at the line **above**.

## One `=` or two

```python skill
cakes = 3
if cakes = 3:
```

```text says
invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

One `=` means **put it in**: *put 3 in the box called cakes.* Two of them ask: ***is*** *it 3?*

`cakes = 3` is an order. `cakes == 3` is a question. In an `if`, there has to be a question.

You'll get this one wrong for the rest of your life. We all do. Now it even asks if you meant the other one.

## The ones that wait

All of them so far have one thing in common: the skill wouldn't start. That's annoying, but it's honest. You're told at once.

The next ones are worse. The skill starts. It says that everything's fine. And only when somebody **asks for cake** does it fall over. Then Emkay says:

> *An error occurred while processing a request in Cake Skill*

And you have to look in the log to see why (`ologs | grep Error`):

| I wrote | It says |
|---|---|
| `speak("There is cake.")` | `name 'speak' is not defined. Did you mean: 'self.speak'?` |
| `self.speek("There is cake.")` | `'CakeSkill' object has no attribute 'speek'. Did you mean: 'speak'?` |
| `random.randint(1, 6)` without fetching `random` first | `name 'random' is not defined. Did you forget to import 'random'?` |
| `"There are " + 3 + " cakes."` | `can only concatenate str (not "int") to str` |

The first three guess what you meant, and all three of them are **right**.

The last one needs a translation. *Concatenate* is a grand word for *put end to end*. `str` is text, and `int` is a number. So it says: *I can only put text together with text, and you've handed me a number.* The way round it is a small `f` in front, and a pair of curly brackets:

```python skill
cakes = 3
self.speak(f"There are {cakes} cakes.")
```

And if you forget the `f`? Then you'll hear something you've never heard before. Try it.

## The ones that say nothing

Then there are the last two. They frighten me the most, because there's **no message at all**.

**The first.** I deleted the line with the `@`. The skill started without a murmur. I asked if there was any cake, and it said:

> *You might have to say that a different way.*

There was a clue, but you had to know what to look for. When it's as it should be, it says `1 intents` when you start it. Now it said `0 intents`. *When someone says* had gone. The rest was still there and ready, and nobody would ever call it. (Chapter 4.)

**The second** is the best of the seventeen. Can you see what's wrong?

```python skill
        self.speak
```

It started. It heard the question. It understood it. The right skill took it. And then: silence. No error. `xray` says ✓ *done*.

The brackets are missing. `self.speak` means *that thing over there that can speak*. `self.speak("…")` means *speak!* The first only **points** at it. And there's nothing wrong with pointing. Python looked over there, nodded, and went on.

**It's the brackets that make it happen.**

## When it bites

Here's what I do, in this order:

1. **Read the last line.** That's where it says what it is.
2. **Find the number.** Go to that line. If it looks right, look at the one above.
3. **Look at the marks.** Do they come in pairs? Are they straight?
4. **What did you change last?** It's nearly always that. Put it back, and see if it works again.
5. Read it out loud. I mean it. *Self dot speak, bracket, quote, there is cake, quote, bracket.* Your ear's better at it than your eye.

:::break Your turn
In the book's Emkay, `bash ~/scripts/02-cake.sh` gives you a fresh cake. Then go through my collection and make them all yourself. One at a time!

You'll have seen every one of them before the day when it's **not** on purpose. And then you'll say: *oh, it's you.*
:::

:::hood Seventeen?
That's the ones I tried. There are more, but it's surprising how seldom you need them. And in Emkay Code, there's somebody who whispers to you *while* you write: hold the mouse over a word, and it tells you what it is and what it wants in its brackets. That's chapter 13.
:::

## Look it up

[Errors, in Python's own tutorial](https://docs.python.org/3/tutorial/errors.html) ·
[What happened? in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/07-the-case-of-the-wrong-answer.html) ·
[Emkay Code](https://emkay.ai/manual/15-making-skills.html)
