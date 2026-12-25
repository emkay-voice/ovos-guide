# 11. A block of your own

There are fourteen cakes, and there are six of you. How many do you get each?

There's a block in Blocks for nearly everything. There isn't one for that. So let's make it.

(You don't come from Blocks? Read on all the same. A block is a function, and functions are what this chapter's really about.)

## What is a block?

Think of one you know: *days until 24 / 12*. You put two numbers **in**. It works something out. And **out** comes a number that you can use somewhere else.

That's exactly what this is:

```python read
def share(skill, cakes, people):
    each = cakes // people
    left = cakes % people
    return f"{each} each, and {left} left over"
```

- `def share` gives it a **name**. That's what it says on the block.
- `cakes` and `people` are the **holes** you can put something in. When somebody uses the block, the two numbers end up in two boxes with those names on.
- `return` is what comes **out**.

And in between is the working out. There are two signs there that we haven't met:

```text prompt
>>> 14 // 6
2
>>> 14 % 6
2
```

`//` is *how many whole ones does everybody get?* `%` is *how many are left over?* You learned that before you learned decimals. (`14 / 6`, with only one stroke, gives 2.3333333333333335. Nobody wants a third of a cake with sixteen decimals.)

Then there's `skill`, right at the front. That's the skill itself, the one that's called `self` in the last chapter. A block lives outside the skill, so it's handed the skill as an ordinary guest. If your block is going to *say* something, then it's `skill.speak("…")`.

:::word function
A piece of a program with a name, which you can use again and again. Something goes in, something's done, and perhaps something comes out. When it's inside a class, like `handle_cake`, it's called a *method*, but it's the same thing.
:::

## Making it in Blocks

Open [Emkay Blocks](https://blocks.emkay.ai). Choose **Blocks** in the list on the left, and then **+ New block**.

![Blocks' own editor for a block. What the block says: share. It gives a value. Two inputs, cakes and people, both numbers. At the bottom there are three lines of Python, and Emkay has checked them.](../images/block-editor.png)

1. **What the block says**: `share`.
2. **The block**: *gives a value*, because something's coming out of it.
3. **Inputs**: press *+ input* twice. Call them `cakes` and `people`, and make both of them a *number*.
4. **Python**: look, the first line's there already! Blocks has made it out of what you've just filled in. You only have to write the three lines inside.

```python file the block editor
each = cakes // people
left = cakes % people
return f"{each} each, and {left} left over"
```

They aren't pushed in here. Blocks does that for you when it puts them in under the `def` line.

It checks your Python while you write, once you've started Emkay on the page. If you hold the mouse over a word, it tells you what it is. Then press **Save the block**.

There it is, in the list, beside all the others. It looks as though it's always been there. Use it:

![The blocks: when someone says how do we share the cakes, set answer to share cakes 14 people 6, and say Everyone gets answer.](../images/share.png)

Press **▶ Try it**, and say *share the cakes*.

> *Everyone gets 2 each, and 2 left over.*

**You've made a block.** Somebody else can use it without knowing what's inside. That's what you've been doing with everybody else's.

## The same thing without Blocks

The block is a function in the skill's own files. Without Blocks, you'd write it at the bottom of `__init__.py`, right out at the edge and outside the class, and call it from in there:

```python skill
    @intent_handler("share.intent")
    def handle_share(self, message):
        answer = share(self, 14, 6)
        self.speak(f"Everyone gets {answer}.")


def share(skill, cakes, people):
    each = cakes // people
    left = cakes % people
    return f"{each} each, and {left} left over"
```

Look at the call: `share(self, 14, 6)`. The skill puts *itself* in the first hole. In there, it's called `skill`. It's the same one, it's just that they call it something different.

:::try
In the book's Emkay, it's here. This one's got both the class and the function in it:

```text terminal
bash ~/scripts/11-share.sh
```

Then open the file, and change `14` and `6` to what you've got at home. *Change, save, load, ask.*
:::

## What have you forgotten?

It works. It's always just at that point that you ought to ask yourself: **what could somebody put in the holes?**

Nobody's come to the party. Put `0` in for *people*:

```text says
ZeroDivisionError: division by zero
```

It's right. You can't share fourteen cakes between nobody. But it ought to say so nicely:

```python file the function
    if people == 0:
        return "all of it, since nobody came"
```

Put that first. When Python gets to a `return`, it's finished in there and goes home. The rest is never read.

You'll find that this is what most of a good block consists of. Two lines that do the work, and four that look after those who use it in a way you hadn't thought of.

:::break Three more blocks
Choose one, and make it in Blocks or in the skill:

- **shout**: a text goes in, and the same text comes out in capital letters. (`text.upper()`)
- **a random compliment**: nothing goes in. (`random.choice`, and an `import` as the first line in the block.)
- **say it three times**: a block that *does something* instead of giving a value. It hasn't got a `return`, it uses `skill.speak(…)` in a loop.

What would happen if somebody put a number in *shout*?
:::

## When you want to know what others have done

Right-click any block in Blocks, and choose **Show its Python**. They're all made this way: *days until*, *today's date*, the lot. If you find one that's nearly right, then press **Make my own block from it**, and change the bit that's wrong.

It's the best textbook there is, and you've had it lying in front of you the whole time.

## Look it up

[Emkay Blocks](https://blocks.emkay.ai) ·
[Blocks that others have made](https://dev.emkay.ai/gallery/#blocks) ·
[Defining functions, in Python's own tutorial](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) ·
[Making skills, in the manual](https://emkay.ai/manual/15-making-skills.html)
