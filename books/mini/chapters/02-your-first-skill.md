# 2. Your first skill

Is there a monster under your bed?

You could look. But that means putting your head down there, in the dark. It is much safer to ask a
computer. So in this chapter you are going to teach Emkay to check for monsters.

It takes about ten minutes. You don't need to know anything, and you can't break anything. (We are going to try, though.)

## Open the workshop

Go to **[blocks.emkay.ai](https://blocks.emkay.ai)** on a computer. Choose **Skill ▾** at the top, and then **New**. It looks like this:

![An empty workshop: drawers on the left, one block in the middle, Emkay on the right](../images/empty.png "full")

- On the **left** are drawers full of blocks.
- In the **middle** is your table. There is already one block on it.
- On the **right** is Emkay, asleep. Press **Start Emkay**.

The first time, Emkay needs a few minutes to wake up. That's fine. You build while it yawns.

## Make it listen

Look at the orange block. It says **When someone says**, and then *hello*. That is Emkay's ear.

Click on *hello*, and write this instead:

> is there a monster under my bed

No question mark. Emkay only hears words, and nobody can hear a question mark.

## Make it answer

Open the blue drawer, **Speak**. Pull out a **say** block, and drop it in the gap beside **do**. It clicks into place. Write
something in it:

![When someone says: is there a monster under my bed. Do: say No. It moved into the wardrobe.](../images/k_one.png)

Read it out loud, from the top: *When someone says "is there a monster under my bed", do: say "No. It moved into the wardrobe."*

That's a program. You just wrote one.

:::try
Press **▶ Try it**. When there is a green tick, type *is there a monster under my bed* to Emkay and press **Send**.

It answers. Out loud. With *your* words.
:::

:::word skill
A **skill** is one thing an assistant can do. Telling the time is a skill. So is telling jokes. You have just made one that checks
for monsters, and nobody in the world has one quite like it.
:::

## Ask it something else

Now ask Emkay: *do you like pizza*

![Emkay says: I'm not sure I understood you.](../images/k_pizza.png)

Fair enough. Nobody taught it about pizza.

But try this one: *are there monsters in my wardrobe*. It doesn't understand that either! And you would have. You'd have thought *ah, monsters
again*.

Emkay doesn't think like that. It compares what you say with the sentences it has been given. This one was too different. So
give it more of them. In the drawer **Listen** there is a block with only a pair of quotation marks. Put two of those under
the first one:

- *are there any monsters in here*
- *check for monsters*

The more ways you give it, the better it gets at guessing the ones you *didn't* think of.

## Make it less boring

An assistant that always says the same thing is funny once. Let's fix that.

1. Throw your **say** block in the bin.
2. Take **say one of** from the **Speak** drawer. Fill it with quotation mark blocks, as many as you like.
3. Open the pink drawer, **Face**, and put *Emkay looks surprised* on top.

![Three ways to ask, a surprised face, and three different answers](../images/k_many.png)

Press **▶ Try it** again, and ask a few times. You never know which one you get:

![Emkay says: Yes. It says you should tidy up down there.](../images/k_tidy.png)

(Somewhere, a parent is nodding.)

:::break
Good programmers break things all the time. It is how you find out what each part is *for*.

Drag the **say** block out of the gap, and leave it lying on the table:

![The say block lies beside the other one, and isn't joined to it](../images/k_broken.png)

Try it, and ask about the monster. What does Emkay do?

It smiles at you and says nothing. It heard you! It went to the gap to see what to do, and the gap was empty. A block that isn't
joined to anything never gets its turn.

Remember this one. One day a skill of yours will be completely silent, and you'll know where to look.
:::

:::hood
Blocks are a costume. Under it there is real code, in a language called **Python**. Press **The code** on the right:

```python
@intent_handler("is_there_a_monster_under_my_bed.intent")
def handle_is_there_a_monster_under_my_bed(self, message):
    _face_expression(self, "surprised", 3)
    self.speak_dialog("say_1")
```

You don't have to understand it. But look: *surprised*, and *3* seconds. Those are yours! Change the 3 in your pink block to a 9, and
watch the code change too.

In chapter 10 we take the costume off.
:::

:::word intent
What you *want* is called an **intent**. "Check for monsters" and "is there a monster under my bed" are different words, but the same intent. That is
why all your sentences live in one block.
:::

:::mission
Pick one, or make up your own.

- ⭐ **Easy:** Teach your skill what a *real* monster answers when you ask if it's home.
- ⭐⭐ **Harder:** Make a second *When someone says* that chases the monster away. What does Emkay say? What does its face do?
- ⭐⭐⭐ **Boss level:** Make a skill that has an excuse ready when you haven't done your homework. Give it ten excuses. Test it on a grown-up.
:::

## What you can do now

- make Emkay **listen** for something
- make it **answer**, and not always the same
- give it more ways to understand you
- find out why it says nothing

Next, we build a skill that farts. And then says it wasn't the one who did it.
