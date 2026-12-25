# 6. Boxes with names on

```python read
cakes = 3
```

*Get a box. Write* cakes *on it. Put 3 in.*

From now on, wherever it says `cakes`, Python looks in the box and uses what's in there. If you put something else in, then the old thing's gone.

It really is the same as in Blocks. What's worth knowing here is **what's in the box**.

## Six and "6"

Try these in Python's own prompt (`python` in the terminal):

```text prompt
>>> 6 * 3
18
>>> "6" * 3
'666'
```

The first is a number. You can count with it. The second has got marks round it, so it's **text**, and three times a text is the text three times.

Python never guesses. It doesn't think *she probably meant the number*. You'd be surprised how much trouble that saves you, and how annoying it is until it does.

## I'd like three cakes

Now it gets interesting. You can leave a hole in a sentence:

```text file number.intent
i would like {number} cakes
```

That goes in the `.intent` file. What the person says in the hole ends up in a box that's called `message.data`:

```python skill
        number = message.data["number"]
        self.speak(f"You asked for {number}. That is {number * 2}.")
```

*Twice as many as they ask for. One each for me.* So I said *I would like three cakes*, and it answered:

> *You asked for three. That is* ***threethree.***

Of course. It's *heard* something. What it's heard is a word, and a word is text. I tried saying *3*, and got *33*. I tried *a dozen*, and got ***a dozena dozen***.

:::try
Hear it for yourself:

```text terminal
bash ~/scripts/06-boxes.sh
```

Then mend it, with the two pieces of code below.
:::

It has to be **made into** a number first. Python has `int("3")`, but it only knows digits, and throws up its hands at *three*. OVOS has somebody who knows words:

```python skill
from ovos_number_parser import extract_number
```

```python skill
        number = extract_number(message.data["number"], lang=self.lang)
        self.speak(f"That is {number * 2}, with one for me each time.")
```

*I would like twenty two cakes.* → *That is 44, with one for me each time.*

It has to know which **language** it is, that's what `lang=self.lang` is for. I forgot it at first. It said:

```text says
extract_number() missing 1 required positional argument: 'lang'
```

And for the sake of completeness I asked for *many* cakes. I got **0**. That's what you get for being vague.

:::word type
What kind of thing is in the box. `str` is text, `int` is a whole number, `float` is a number with a decimal point, `list` is a row of things, `bool` is yes or no. If you're not sure: `type(cakes)`.
:::

:::blocks
It's the ones under **Variables**: *set cakes to 3*. There's one difference. A variable in Blocks belongs to the whole skill, so in Python it becomes `self.cakes`. What `self` is, is in chapter 10.
:::

## A box with room for more

```python read
kinds = ["carrot", "chocolate", "apple"]
```

Square brackets, and commas between. That's a **list**. You get one of them out by its number, and here's the joke that programmers have been telling for fifty years: ***they count from zero.***

```python read
kinds[0]      # carrot
kinds[2]      # apple
kinds[3]      # list index out of range
```

*Out of range*: there isn't any number three. There are three of them, and they're called 0, 1 and 2.

## A box with labels

The other kind has names instead of numbers:

```python read
prices = {"carrot": 12, "chocolate": 15}
prices["carrot"]      # 12
```

Curly brackets, and it's called a **dictionary**. You've already met one: `message.data` is one of those. It's where everything about what was said is lying, and you ask for it by name.

If you ask for one that isn't there, you get the shortest error message in the book:

```text says
KeyError: 'number'
```

It doesn't say *I couldn't find any label called number, sorry*. It just says the word. The polite way of asking is with `.get`, where you say what you'd like instead:

```python read
message.data.get("number", "none")
```

## What's in it?

When something's wrong, it's nearly always because there's **something different in the box from what you thought**. So look!

```python skill
        self.log.info(f"number is {number!r}")
```

`self.log.info` writes in the log, and says nothing out loud. And `!r` is a small trick that's worth its weight in gold: it shows it *with the marks on*. Then you can see the difference between `3` and `'3'`:

```text terminal
ologs | grep "number is"
```

```text says
INFO - number is '3'
```

There. It was text. Now you know what's wrong, and it took you half a minute.

:::break Two names on one box
This one takes a bit of thought. Try it in Python's prompt:

```text prompt
>>> mine = ["carrot"]
>>> yours = mine
>>> yours.append("apple")
>>> mine
```

What have *I* got? I haven't done anything!

And what if the second line says `yours = list(mine)`?

Remember this one. It'll come back and bite me in chapter 15.
:::

## Look it up

[Strings, numbers and lists](https://docs.python.org/3/tutorial/introduction.html) ·
[Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries) ·
[The holes in the sentence](https://emkay.ai/ovos-guide/sentences/04-the-holes-in-the-sentence.html) ·
[Numbers are not numbers](https://emkay.ai/ovos-guide/sentences/05-numbers-are-not-numbers.html)
