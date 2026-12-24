# 3. It wasn't me

This chapter is about farting.

It is also about one of the most important ideas in all of programming. But mostly farting.

## Borrow a fart

Emkay can't fart by itself. (I checked.) Luckily, somebody has already made a block for it, and you may borrow it. Open
**[this link](https://blocks.emkay.ai/?block=andlo/ovos-skill-fart-blocks/shared/fart.emkay-block.json)**.

Before you get the block, you are shown what is inside it:

![Use this block? Emkay shows all of the block's Python, and says: only use blocks you trust](../images/k_foreign.png "full")

:::word trust
A block somebody else made can do *anything* on your Emkay, so Emkay always shows it to you first. You won't understand all of it. But you can see that it is
about sound, with words like *how deep it starts* and *how much it flaps*.

It's the same with every program and app you'll ever install. Ask yourself: who made this? And why?
:::

Press **Use it**. The block is waiting in the drawer called **Blocks**.

Now choose **Skill ▾** and **New**, and build this:

![When someone says fart or let one rip: fart for 1 second, and look up for 3 seconds](../images/k_fart.png)

The *1* is from the drawer **Numbers**. The face is from **Face**. Looking up at the ceiling is important. It's what you do.

:::try
Press **▶ Try it**, and say *fart*. Then say it again. It is never quite the same fart twice.

When you've stopped laughing, read on. Take your time.
:::

## The dog did it

What does everybody say when you ask who it was? *It wasn't me.*

And what do they say when you ask *again*? That's the interesting part. The first time, Emkay should lie. The second time, it should give up. So Emkay
has to **remember** if it has lied already.

Skills don't remember anything, unless you give them somewhere to put it. Think of a box with a label on it. We write **lied** on the
label, and in the box there is either *true* or *false*.

:::word variable
A box with a name on it, where a program keeps something: a number, a word, or just *true* or *false*. It's called a **variable** because what is in it can
vary. The points in your favourite game are in a variable. So is your name.
:::

Open the drawer **Variables**, press **Create variable**, and call it *lied*.

## If and else

Next, Emkay has to *choose*. That's what the blue-grey blocks in the drawer **If** are for. Take the one with both **do** and **else**, and build this
beside the first one:

![When someone says did you fart: if lied, laugh, say OK, you got me, and set lied to false. Else say it wasn't me, it was the dog, and set lied to true](../images/k_lie.png)

Read it out loud:

*If I have already lied: laugh, and say "OK, you got me." Else: say it was the dog, and remember that I lied.*

:::try
1. *fart*
2. *did you fart* → **"It wasn't me. It was the dog."**
3. *was that you* → **"OK, you got me."**

You asked about the same thing twice, and got two different answers. It almost feels as if there's somebody in there! There isn't. There is a box with
*true* in it.
:::

:::break
Pull out the block **set lied to true**, and throw it away. What happens now, when you ask again and again?

Emkay lies *forever*. It never remembers that it has done it already, so every time is the first time.

Forgetting to change the box is one of the most common mistakes there is. Grown-up programmers do it every week.
:::

:::hood
Here it is as Python. The words are nearly the same as on your blocks:

```python
@intent_handler("did_you_fart.intent")
def handle_did_you_fart(self, message):
    if self.lied:
        _face_expression(self, "laughing", 3)
        self.speak_dialog("say_1")
        self.lied = False
    else:
        self.speak_dialog("say_2")
        self.lied = True
```

Can you find the box with the label? Can you find the dog? (That one is a trick. The dog is hiding in *say_2*. Emkay keeps what it says in files of their
own, so it can fart in fourteen languages.)
:::

:::teacher
Do you want somebody to practise with? Emkay has a **Code Teacher**. Open
[the Emkay with the teachers in it](https://app.emkay.ai/?setup=school-mads-12), and say *teach me programming*. The first time, it takes a moment to fetch the teacher.
(It will call you Mads. That's just the name of its pretend pupil.)

![The Code Teacher shows a few lines of Python and asks: how many times does Emkay say Woof?](../images/k_teacher.png "full")

When the teacher is there, you can also ask it things, like *what is a variable*. If its questions are too hard, begin with the lessons in Blocks. There, Emkay gives you a problem, and
then *tries your skill by talking to it*. These two fit this chapter:

- [Ask and remember](https://blocks.emkay.ai/?learn=remember): more about boxes with names on
- [Guess my colour](https://blocks.emkay.ai/?learn=ifelse): more about *if* and *else*
:::

:::mission
- ⭐ **Easy:** Who else could have done it? Use **say one of**, so it isn't always the dog.
- ⭐⭐ **Harder:** What if you ask *did you fart* when nobody has farted? Right now Emkay blames the dog for nothing. Make one more box, called *farted*, and fix it.
- ⭐⭐⭐ **Boss level:** Make a skill that says *I'm not telling* the first **three** times you ask for a secret, and then tells it. You need a box with a number in it.
:::

## What you can do now

- use a block somebody else made, and look at it first
- make a skill **remember** something in a variable
- let it **choose**, with *if* and *else*

You will find those two in every game, every app and every robot in the world. And you learned them from a fart.
