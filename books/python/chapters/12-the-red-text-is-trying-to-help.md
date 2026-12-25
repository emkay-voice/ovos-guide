# 12. The red text is trying to help

:::try
This skill falls over when you ask it:

```text terminal
bash ~/scripts/12-red.sh
```

*An error occurred while processing a request in Cake Skill*, says Emkay. Then write `ologs -l error`, and go down to the bottom.
:::

There it is:

```text says
Traceback (most recent call last):
  File "/lib/emkay/ovos_utils/events.py", line 74, in wrapper
    handler(message)
    ~~~~~~~^^^^^^^^^
  File ".../ovos-skill-cake.guide/__init__.py", line 9, in handle_cake
    self.tell_how_many("three")
    ~~~~~~~~~~~~~~~~~~^^^^^^^^^
  File ".../ovos-skill-cake.guide/__init__.py", line 12, in tell_how_many
    half = cakes / 2
           ~~~~~~^~~
TypeError: unsupported operand type(s) for /: 'str' and 'int'
```

Most people close the window.

It's a pity, because it's the most helpful thing there is on the whole computer. It's a letter from somebody who was **there** when it happened. You just have to know that it's written upside down.

## Read it from the bottom

**The last line** says *what*:

> `TypeError: unsupported operand type(s) for /: 'str' and 'int'`

*I was asked to divide a text by a number, and I can't.* You can translate that one by now.

**Just above it** is *where*:

> `line 12, in tell_how_many`
>
> `half = cakes / 2`

It's even underlined it for you. The little hat, `^`, is pointing at the `/`.

**Above that** is *how we got there*: from line 9, where somebody said `self.tell_how_many("three")`. ***Aha.*** `"three"`. There's your text.

It *went wrong* on line 12. The *mistake* is on line 9. That's quite common, and that's why it gives you both.

**And at the top**, there's something in a file you've never heard of. That's OVOS itself, calling your skill. There's nearly always something like that. You can jump over it. Look for **your own** file, that's where you can do something.

:::word traceback
The way back. Who called whom, right up to the one where it broke. The latest is at the bottom.
:::

## Where is it?

In Emkay it's in the log. When it says *An error occurred while processing a request in Cake Skill*, go to the terminal:

```text terminal
ologs -l error
```

`-l error` means *only the bad things*. There may well be some that have nothing to do with you. Yours is at the bottom.

And there's a shortcut. `xray` shows the last line of it, right where you're standing:

```text terminal
$ xray "is there any cake left"
    …
    0.91s  ✗ CakeSkill.handle_cake: "unsupported operand type(s) for /: 'str' and 'int'"
```

## The six you'll meet

There are a good sixty kinds of errors in Python. You'll meet these ones:

| It says | It means | Look for |
|---|---|---|
| `SyntaxError` | *I can't read this* | a mark that's missing (chapter 7) |
| `NameError` | *I don't know that word* | spelling, `self.`, or an `import` you forgot |
| `AttributeError` | *it hasn't got one of those* | spelling, after a dot |
| `TypeError` | *wrong kind of thing* | text and numbers (chapter 6) |
| `KeyError`, `IndexError` | *there isn't one of those in here* | what's in the box? |
| `ModuleNotFoundError` | *there's no shop called that* | spelling, or `pyproject.toml` |

## Ask it questions

When the letter isn't enough, then you have to ask for yourself. The best tool for that is one line long:

```python skill
        self.log.info(f"cakes is {cakes!r}")
```

Put it *just before* the place where it goes wrong. Ask again, and look in the log.

You might think that's only for beginners. It isn't. It's what they do after thirty years as well. The difference is that they do it **at once**, instead of sitting there for an hour first, being sure that they know what's in the box.

## And don't do this

There's a way of making all errors go away. You'll see it here and there, and it looks clever:

```python skill
        try:
            self.speek("There is cake.")
        except Exception:
            pass
```

*Try this. If it goes wrong: never mind.*

I put it in. No error! It started, it heard the question, and it said nothing. There was nothing in the log, and `xray` said ✓ *done*. I'd spelt *speak* wrong, and I'd forbidden the only one who knew it to tell me.

**Never throw the letter away unread.** If you want to catch an error, then do it because you know *which* one's coming, and have something better to say:

```python skill
        try:
            number = int(message.data["number"])
        except ValueError:
            self.speak("I didn't get how many.")
            return
```

That one's good manners. The first one's sweeping it under the carpet.

:::break Letters from the machine
Break the cake skill in three new ways of your own. *Don't* look at what you did. Read only the last line, and see if you can work out what it was from that.

Or swap with somebody: you break theirs, and they break yours.
:::

## Look it up

[Errors and exceptions](https://docs.python.org/3/tutorial/errors.html) ·
[Every error Python has](https://docs.python.org/3/library/exceptions.html) ·
[A good question, in the pull request book](https://emkay.ai/ovos-guide/pull-request/03-a-good-question.html)
