# 4. What the @ is for

This one:

```python read
    @intent_handler("cake.intent")
    def handle_cake(self, message):
```

Lots of people make skills for a long time without being able to explain it. They know that it has to be there. They know that it stops working when it isn't. That'll get you a long way.

## A note on the door

`def handle_cake` makes a thing that can be done, and gives it a name. That's all. It doesn't get done. It's a room with nobody in it.

The `@` line sticks a note on the door. It says: ***when somebody says one of the sentences in cake.intent, then go in here.***

It isn't part of the room. It's stuck on the outside, just above. And it's read *once*, when the skill starts: OVOS walks down the corridor, reads all the notes, and writes them down in its own list. Afterwards, it knows where to go.

So if you take away the note, then the room's still there, and it's as good as ever. Nobody comes.

:::word decorator
A line with an `@` in front that's put right on top of a `def`, and does something with it. There are lots of them. In a skill, they nearly always say *when*.
:::

## Two rooms

```python skill
    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak("There is cake.")

    @intent_handler("eat.intent")
    def handle_eat(self, message):
        self.speak("Yum.")
```

`2 intents`. Two notes, two rooms. And two files: *is there any cake left* is in `cake.intent`, and *eat a cake* is in `eat.intent`.

You could also put **two notes on the same door**:

```python skill
    @intent_handler("cake.intent")
    @intent_handler("eat.intent")
    def handle_cake(self, message):
        self.speak("Cake it is.")
```

It works! Both sentences lead into the same room.

:::try
Here's the skill with two rooms:

```text terminal
bash ~/scripts/04-notes.sh
```

It asks both questions. Then open it, and take away one of the notes. How many intents does it say when you load it?
:::

## Two rooms with the same name

But look out for this one. It happens when you've copied something and only changed half of it:

```python skill
    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak("There is cake.")

    @intent_handler("eat.intent")
    def handle_cake(self, message):
        self.speak("Yum.")
```

`1 intents`. *Eat a cake* works. *Is there any cake left* has gone, and nobody's saying anything about it.

They're both called `handle_cake`. When Python gets to the second one, it thinks that you've changed your mind. The old one's thrown out, and the note went with it.

The names of the rooms can be anything you like, by the way. OVOS doesn't care. They only have to be **different**.

## When the note's wrong

What if it says something on the note that doesn't exist? I wrote `cakes.intent`, with an *s*. The file's called `cake.intent`.

It starts. It says that all's well. It says `0 intents`.

You have to look in the log to find it:

```text terminal
ologs | grep "Unable"
```

```text says
ERROR - Unable to find "cakes.intent"
```

There it is. It *did* say so, only very quietly, in another room.

And if you forget the brackets altogether, `@intent_handler`, with nothing after it? `0 intents` again, and this time there's nothing you can use in the log either.

So once more: **count your intents.** That small number catches more mistakes than anything else in this book.

## Others you'll meet

You don't have to learn them. It's only so that you'll recognise them when you open somebody else's:

| It says | It means |
|---|---|
| `@intent_handler("x.intent")` | when somebody says one of these |
| `@fallback_handler(priority=90)` | when nobody else understood it |
| `@conversational_intent("x.intent")` | when somebody says one of these *and we were already talking* |
| `@property` | this is something you ask for, and it's worked out while you wait |

:::break Notes and rooms
There are three notes and two rooms here. What's going to happen? What will the number be? Guess, and then try it.

```python skill
    @intent_handler("cake.intent")
    def handle_a(self, message):
        self.speak("A")

    @intent_handler("cake.intent")
    @intent_handler("eat.intent")
    def handle_b(self, message):
        self.speak("B")
```

(`eat.intent` is there already, if you use `04-notes.sh`. It's next to the other one, in `~/cake/ovos_skill_cake/locale/en-US/`.)
:::

## Look it up

[Understanding: how sentences find a skill](https://emkay.ai/ovos-guide/universe/03-understanding.html) ·
[When nobody understood](https://emkay.ai/ovos-guide/question/07-when-nobody-understood.html) ·
[Decorators, properly explained](https://docs.python.org/3/glossary.html#term-decorator)
