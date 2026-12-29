# 10. Taking the costume off

Do you remember this, from the very first skill you made?

> Blocks are a costume. Under it there is real code.

It's time to take it off.

## It was Python all along

Open your lucky die in Blocks, and press **The code** on the right. There is a lot of it, but the part that matters is only this:

```python
@intent_handler("roll_my_lucky_die.intent")
def handle_roll_my_lucky_die(self, message):
    self.number = random.randint(1, 6)
    self.speak_dialog("say_1", {"number": self.number})
```

Put it beside the blocks, and read them line by line:

| On the blocks | In Python |
|---|---|
| When someone says *roll my lucky die* | `@intent_handler("roll_my_lucky_die.intent")` |
| do | `def handle_roll_my_lucky_die(self, message):` |
| set *number* to random integer from 1 to 6 | `self.number = random.randint(1, 6)` |
| say *You rolled {number}!* | `self.speak_dialog("say_1", {"number": self.number})` |

It's the same thing, said in two ways. If you can read one of them, you can nearly read the other already.

:::word Python
A **programming language**, made by a Dutchman called Guido van Rossum. It isn't named after the snake. It's named after *Monty Python*, a group of comedians who once made a sketch about a dead parrot. People who drive cars on Mars use it. So do people who draw
cartoons. So do you.
:::

## So why change?

Blocks are great, because they can't be put together wrong. The pieces only fit where they make sense. But they're slow, when you know what you want. It's like writing a letter with fridge magnets.

Letters are faster. But now nobody stops you from forgetting a bracket.

You don't have to choose. A lot of people who write code all day still draw boxes on paper first.

## Meet the agent, properly

In the last chapter, you broke into a secret agent. Here is the piece where it decides if you may come in:

```python
PASSWORD = "banana"

def handle_knock(self, message):
    """Somebody sent agent.knock on the bus."""
    if message.data.get("password") == PASSWORD:
        self.speak("Welcome, agent. The biscuits are in the blue box.")
    else:
        self.speak("I am just a normal computer. Go away.")
```

You have never seen some of these words before. But you know what they do, don't you? There's the *if*. There's the *else*. There's something being said.

Here are the four things that are worth knowing:

1. **Two equals signs.** `=` means *put this in the box*. `==` asks *are these two the same?* Everybody mixes them up. Everybody.
2. **The colon.** `if …:` has a `:` at the end. It means *and here comes what to do*.
3. **The empty space.** What's pushed to the right belongs to the line above. In Blocks it was a gap with things in it.
4. **Three quotation marks.** `"""` is a note for *people*. Python doesn't care what's in it. You'll thank yourself for it next year.

## Change it

Open the terminal again, with the agent in it (`sh ~/scripts/agent.sh`, if it has gone to sleep). Then open the code in a small editor called **nano**:

```
nano ~/agent/ovos_skill_agent/__init__.py
```

Move around with the arrow keys. Find the line with *Go away*, and make the agent say something else. Something that's more *you*.

Then press **Ctrl** and **O** to save it, **Enter** to say yes, and **Ctrl** and **X** to get out. Wake it up again, and knock:

```
emkay skills load ~/agent
bus emit agent.knock
```

:::try
Give the agent a second password that does something else. After the first `self.speak(...)`, you can put this in, just above `else:`

```python
    elif message.data.get("password") == "tomato":
        self.speak("That was last week's password.")
```

`elif` is short for *else, if*. It has to stand right under the `if`, with just as much space in front of it. You are writing code now. By hand.
:::

:::break
Remove the first `"` from the line with the password, save it, and load the skill again.

```
  ✗ __init__.py, line 5: unterminated string literal (detected at line 5)
      PASSWORD = banana"
                       ^
```

There's the line. There's a little arrow. And there's the reason: somebody started a text, and never finished it. (*String* is what programmers call a piece of text.)

Everything that goes wrong is written down too, in a diary called the **log**. Ask what it says about the agent:

```
ologs -l error agent
```

You get a whole page of it. Don't panic. You don't have to read it now. But one day something goes wrong, and nobody tells you why. Then you know where to look.

Now put it back. You've just done what a programmer does most of the day.
:::

## Three places to go from here

- **Stay in Blocks**, and make one block of your own. Right-click on a block, and choose *Show its Python*. You can put a bit of Python in the middle of all your blocks.
- **Learn more Python.** In Blocks, press **🎓 Learn to code**. Emkay gives you small tasks, and then checks your skill by talking to it.
- **Get a proper workshop.** **[Emkay Code](https://dev.emkay.ai/code/)** is the editor that grown-up programmers use, with Emkay inside it. Press **Emkay Code →** in Blocks to take your skill with you. It is a bit like moving from a tricycle to a motorbike, so do have a look, but don't
  be cross with yourself if you drive back again.

:::hood
What about the word `say_1`? Why doesn't it just say *You rolled {number}!* there?

Because what Emkay **says** is in a file of its own, one for each language. In Blocks, you can press **+ language** and write what it should say in Spanish. The code stays exactly the same. That is why somebody in Portugal can translate your skill without knowing
any Python, and without being able to break it.

(The agent does it the *lazy* way, and writes the words in the code. It only speaks English. Bad agent.)
:::

:::mission
- ⭐ **Easy:** Find the line with `random.randint` in the code of one of your own skills. Change the numbers on the *blocks*, and watch the code change.
- ⭐⭐ **Harder:** Make the agent count how many wrong passwords it has heard. You need a box: `self.wrong = 0` in `initialize`, and `self.wrong = self.wrong + 1` in the right place.
- ⭐⭐⭐ **Boss level:** After three wrong ones, it must sound the alarm. What does it say? What does its face do? (You sent a wink in chapter 9. A skill can do it as well.)
:::

## What you can do now

- find your blocks in the code
- know the difference between `=` and `==`
- change real Python, and start it again
- find the one line that matters in a long error

You can give a computer orders now, in its own language. But there's another kind of computer program that everybody is talking about, and that one doesn't follow orders like that. It **guesses**.
