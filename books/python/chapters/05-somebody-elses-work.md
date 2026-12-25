# 5. Somebody else's work

The top of the program is a shopping list.

```python read
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill
```

*From that shop, get me that thing.* Python knows very little when it wakes up. It can do sums, it can put text together, and that's about it. Everything else, you have to ask for.

And you **can** ask for it. That's what's so good about it. There are people who've spent years making something that you can fetch with one line.

## Two ways of asking

Let's have the skill answer a bit differently from time to time. Python has a drawer for things to do with chance. It's called `random`.

```python skill
import random
```

Now you've got **the whole drawer**. When you want something from it, you say which drawer it's in:

```python skill
        self.speak(random.choice(["There is cake.", "There was cake."]))
```

The other way is to take out **one thing**, and put it on the table:

```python skill
from random import choice
```

Then it's lying there, and you don't have to say where it came from:

```python skill
        self.speak(choice(["There is cake.", "There was cake."]))
```

Both are right. The first one's longer, and you can always see where a thing came from. I use that one for drawers, and the other for the two or three things that I need all the time, like `intent_handler`.

**What you can't do is mix them.** `from random import choice` at the top, and `random.choice(…)` further down:

```text says
name 'random' is not defined
```

*You put a* choice *on the table. I don't know about any* random*.*

:::try
The skill with `random` in it:

```text terminal
bash ~/scripts/05-shop.sh
```

Ask a few more times, with `xray "is there any cake left"`. Then open it, and give it three more answers to choose from.
:::

## Three kinds of shop

| | For example | How do you get it? |
|---|---|---|
| **Python's own** | `random`, `datetime`, `json` | it's there already |
| **others'** | `ovos_workshop`, `requests` | it has to be installed, and written in `pyproject.toml` |
| **your own** | a file beside `__init__.py` | you wrote it yourself |

If you get it wrong, you're told at once, and it doesn't start:

```text says
Failed to load skill: ovos-skill-cake.guide (No module named 'cakes')
```

*There's no shop called that.* It's either spelt wrong, or it isn't installed.

```text says
cannot import name 'choise' from 'random'
```

*There is a shop, but they haven't got that.* It's spelt wrong. It nearly always is.

:::hood The shopping list for others
There's a file beside the skill with a line like this:

```toml read
dependencies = ["ovos-workshop>=0.0.15,<10.0.0"]
```

It's the same shopping list, only for whoever's going to **install** your skill. If you use something from other people and forget to put it there, then it works on your machine and nowhere else. That's the most common mistake in the whole world, and nobody finds it themselves.
:::

## What can it do?

How are you supposed to know that `random` has a `choice`?

You ask. In the terminal, write `python`, and you get another prompt, `>>>`. This one speaks Python. It answers straight away, and nothing you do in there gets into the skill:

```text prompt
$ python
>>> import random
>>> help(random.choice)

choice(seq)
    Choose a random element from a non-empty sequence.

>>> random.choice(["carrot", "chocolate"])
'chocolate'
```

`help( )` works on everything. **Ctrl+D** gets you out.

It's the best place there is for finding out *"what does this do?"* Try it there first, on its own. When it does what you want, you put it in the skill.

:::warn Whose shop is it?
When you fetch something that others have made, it's allowed to do whatever *you're* allowed to do. Python's own drawers are fine. For anything else, take a look first: who made it? Do others use it? When was it last changed? And check the spelling. There are people who make packages with *nearly* the same name as the good ones.
:::

:::break Look in a drawer
Here are three drawers that Python has already. Open them with `import`, and write `dir(datetime)` to see everything that's in it, or `help( )` to be told more:

- `datetime`: what day is it?
- `calendar`: try `print(calendar.month(2026, 12))`
- `this`: just `import this`, and read

Can you get the skill to say *something* from one of them?
:::

## Look it up

[Everything in Python's own drawers](https://docs.python.org/3/library/) ·
[random](https://docs.python.org/3/library/random.html) ·
[A skill in twenty lines, in the big book](https://emkay.ai/ovos-guide/universe/05-a-skill-in-twenty-lines.html)
