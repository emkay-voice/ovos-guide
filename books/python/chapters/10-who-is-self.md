# 10. Who is self?

It's everywhere. `self.speak`. `self.log`. `self.lang`. And inside the brackets, all alone: `def handle_cake(self, message)`.

*Who is it?*

It's the skill itself. When the skill says `self`, it's pointing at its own chest. ***My** mouth. **My** log. **My** language.*

It's no odder than that. But you have to *say* it. Python doesn't guess whose mouth you're thinking of:

```text says
name 'speak' is not defined. Did you mean: 'self.speak'?
```

## Where it all comes from

```python read
class CakeSkill(OVOSSkill):
```

There's a word in the brackets. It means: *a CakeSkill is an OVOSSkill, and can do everything that one of those can. And then there's a bit more.*

You've never written how to speak. You've never written how to look in a file and find sentences either. `OVOSSkill` can do that. There are thousands of lines in it that somebody else has written, and with one pair of brackets, they're yours.

:::word class
A drawing of a thing. `CakeSkill` is the drawing. When Emkay starts up, it builds *one* from it, and that one is `self`.
:::

## A box that's still there tomorrow

Now for the important thing. Here's a skill that counts the cakes. You can take one every time you ask:

```python skill
    def handle_cake(self, message):
        cakes = 3
        cakes = cakes - 1
        self.speak(f"Now there are {cakes}.")
```

I asked three times:

> *Now there are 2.*
>
> *Now there are 2.*
>
> *Now there are 2.*

The magic tin! What's gone wrong?

`cakes` is a box that's *inside* `handle_cake`. When you've finished in there, the light's turned off and the box is thrown out. The next time, everything starts from the top: a new box, with 3 in it.

If it's going to be there next time, it has to belong to **the skill**, and not to the room:

```python skill
    def initialize(self):
        self.cakes = 3

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.cakes = self.cakes - 1
        self.speak(f"Now there are {self.cakes}.")
```

> *Now there are 2.*
>
> *Now there are 1.*
>
> *Now there are 0.*

`cakes` is a note on the table in the room. `self.cakes` is a note in the skill's own pocket.

And `initialize` is a name that OVOS knows. It's called once, when the skill's just started. It's the right place to put things in your pocket.

If you forget that, you'll hear about it:

```text says
'CakeSkill' object has no attribute 'cakes'
```

*I'm looking in my pocket. There's nothing called that.*

:::hood And after it's been turned off?
Ask a fourth time, and it says *Now there are -1*. (Chapter 8!) And if you start Emkay again, there are three again. A pocket isn't a safe.

If it's to survive a restart, it has to go in the settings, which are a dictionary that OVOS saves for you:

```python skill
        cakes = self.settings.get("cakes", 3) - 1
        self.settings["cakes"] = cakes
```

I asked twice, and it said 2 and 1. Then I loaded the skill again from scratch. It said **0**. It had remembered.
:::

:::try
It asks three times:

```text terminal
bash ~/scripts/10-self.sh
```

Then open it, and take `self.` away from all three places. What does it say now, and why?
:::

## That lonely one in the brackets

```python read
    def handle_cake(self, message):
        self.speak("There is cake.")
```

Why's it there as well? You never put it there when you *use* something: it's `self.speak("There is cake.")`, and not `self.speak(self, "There is cake.")`.

Because Python puts it there for you. What's in front of the dot is handed in as the first thing in the brackets. So everything that lives in a class has to have somewhere to receive it, and by agreement that place is called `self`.

I tried leaving it out:

```python skill
    def handle_cake(message):
        self.speak("There is cake.")
```

```text says
name 'self' is not defined
```

It starts fine. Only when somebody asks for cake does it find out that it doesn't know who it is.

The rule's easy, at any rate: **every `def` in a skill starts with `self`.**

## Your own rooms

You can make things that have no note on the door as well. Nobody can *say* them. You call them yourself:

```python skill
    def how_many(self):
        if self.cakes == 1:
            return "one cake"
        return f"{self.cakes} cakes"

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak(f"I have got {self.how_many()}.")
```

`return` means *hand this back to the one who asked*, and then it's finished in there.

It's worth doing when you've written the same thing twice. Or when a room's got so big that you can't see from one end of it to the other.

:::break The guest book
Make the skill remember **who** has eaten: *Holger has eaten a cake*. You'll need a hole in the sentence (chapter 6), and a list in your pocket.

And then a question: *who has eaten the cake?*

(Did you use `self.` every time? Try leaving it out in one place, and see which of the errors you get.)
:::

## Look it up

[Classes, in Python's own tutorial](https://docs.python.org/3/tutorial/classes.html) ·
[Remembering and waiting](https://emkay.ai/ovos-guide/universe/07-remembering-and-waiting.html) ·
[What it remembers](https://emkay.ai/ovos-guide/house/05-what-it-remembers.html)
