# 9. Round and round

```python skill
        for kind in ["carrot", "chocolate", "apple"]:
            self.speak(f"There is {kind} cake.")
```

*There is carrot cake. There is chocolate cake. There is apple cake.*

*For each one in the list: take it, call it* kind*, and do this.* When there aren't any more, it's finished.

`kind` is a box, just like in chapter 6. You think up the name yourself. It gets something new in it for every round.

:::try
```text terminal
bash ~/scripts/09-loops.sh
```

Then open it, and put your own cakes in the list. How many can it say before you can't bear it any more?
:::

:::blocks
It's under **Repeat**: *for each item in list*. *Repeat 10 times* is there too, and that one's called `range` in Python.
:::

## Three times

If you just want something done three times, there's `range`:

```python skill
        for n in range(3):
            self.speak(f"Cake number {n}.")
```

*Cake number 0. Cake number 1. Cake number 2.*

Yes. From zero. And it stops **before** three. If you want them the way people count, then you have to write `range(1, 4)`: *from one, and stop before you get to four.*

It feels silly. There's a reason for it, and it's quite a good one: `range(3)` gives you precisely three, and they're precisely the numbers that three things in a list have got. But you'll still be one off now and then. Everybody is. It's so common that it has a name of its own.

:::word off-by-one
One too many, or one too few. If you want a fence ten metres long with a post for each metre, how many posts do you need? (It isn't ten.)
:::

## But who wants to listen to that?

Try it out loud. *There is carrot cake. There is chocolate cake. There is apple cake.* It's unbearable. On a screen it's fine: you skim it. But you can't skim a voice.

So for a voice, you nearly always want to **gather it up first**, and then say it once:

```python skill
        kinds = ["carrot", "chocolate", "apple"]
        self.speak("There is " + " and ".join(kinds) + ".")
```

*There is carrot and chocolate and apple.*

`join` puts a list together into one text, with whatever you like in between. It looks the wrong way round (the glue comes first, and then the things that are to be glued), and you get used to it.

It's one of the differences between making something that *writes* and something that *talks*. There's a whole book about those: [What Did I Just Say?](https://emkay.ai/ovos-guide/sentences/)

## Only some of them

A loop with an `if` in it. You can do an awful lot with just those two:

```python skill
        good = []
        for kind in kinds:
            if kind != "carrot":
                good.append(kind)
```

*Start with an empty list. Go through them all. If it isn't carrot, put it in.*

You'll see the same thing written on one line. It's called a *list comprehension*, and it's only shorthand:

```python skill
        good = [kind for kind in kinds if kind != "carrot"]
```

Read it from the middle: *for each kind in kinds, if it isn't carrot: kind.* You don't have to write them like that. You just have to not be frightened when you meet one.

## The one that never stops

```python read
        while cakes > 0:
            self.speak("Yum.")
```

`while` means *as long as*. As long as there's cake, say yum.

How long is that? There's nobody eating any! Inside the loop, there isn't anything that makes `cakes` smaller. So it's going to say *yum* until the end of the world, or until you pull out the plug.

```python skill
        while cakes > 0:
            self.speak("Yum.")
            cakes = cakes - 1
```

**Whenever you write `while`, ask yourself: what makes it stop?** Point at the line. If you can't, then there isn't one.

:::warn In a browser it's worse
On an ordinary computer, a loop like that keeps *one* thing busy. In Emkay there's only one to go round, and it does everything: listens, thinks, looks after the terminal. If it's caught in a loop, there's nobody left to hear that you're pressing Ctrl+C. (I tried. Everything stood still.)

If it happens, reload the page. The skill you loaded from your home folder is gone then, and so is what you'd written in it. So **use `for` whenever you can.** It always stops.
:::

:::break Ten in the bed
Get the skill to count down: *three cakes left, two cakes left, one cake left, no cake left.*

`range` can go backwards, if you give it a third number: `range(3, 0, -1)`.

Can you get it to say *one cake* and not *one cakes*? (That's an `if`.)
:::

## Look it up

[for and range](https://docs.python.org/3/tutorial/controlflow.html#for-statements) ·
[List comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions) ·
[Dice, rockets and eggs, in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/05-dice-rockets-and-eggs.html)
