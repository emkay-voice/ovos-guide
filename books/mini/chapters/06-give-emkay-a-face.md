# 6. Give Emkay a face

Say *"Oh, great"* as if you've just got a puppy. Now say it as if you've just stepped in something the puppy did.

Same words! It was your face that did it. (And your voice.) People can hear what you say, but they can *see* what you mean. That's why Emkay has a face.

## One little wink

You have used **Emkay looks …** a few times already. Now let's do several in a row. In the drawer **Face** you will find a block called **Emkay does these expressions, one after the other**. Put three faces in it. And then, under it, a **wait** block from **Time and date**:

![When someone says tell me a secret: look left for 1 second, look right for 1 second, wink for 1.5 seconds. Wait 4 seconds. Then say I am really a toaster.](../images/c_secret.png)

:::try
*tell me a secret*

![Emkay looks to one side, and then to the other](../images/e_secret0b.png "full")

First it checks if anybody is listening. *Then* it tells you. Take the faces away, and it's just a sentence about a toaster.
:::

:::break
Throw away the **wait** block. Now Emkay looks around and tells you the secret *at the same time*. It is a terrible spy.

The faces don't hold up the rest of the skill. Emkay starts making them, and goes straight on to the next block. People can do two things at once as well, but we usually don't, if it's a secret.
:::

Look at the seconds. One second is a quick look. Three seconds is suspicious. Five seconds is creepy. Try them all.

Cartoonists know this. A joke isn't funny because of what happens. It's funny because of *when* it happens.

## Be somebody else

Emkay can also change its whole face, and keep it on. The block is called **Emkay's face**, and you choose the shape and the colours:

![Two skills: be a robot changes the face to robot and amber, and says Beep boop. Be yourself puts the own face back](../images/c_robot.png "full")

![Emkay as an amber robot](../images/e_robot0.png)

Always make a way back! *Emkay's own face again* gives it back the face it had. It's rude to borrow somebody's face and not return it.

:::break
What happens if you use a face with **0** seconds? And with **1000**?

Good programmers always try the smallest and the biggest number they can think of. That's where the bugs live.
:::

## Draw your own

There's a block called **give Emkay my face**, too. With that one you draw the eyes and the mouth yourself. Here's a question to think about while you draw: how *little* can you draw, so that it's still a face?

Two dots and a line are enough. People see faces in cars, in houses and in plugs. We can't help it.

:::word expression
What a face *says*, without words. Emkay has more than twenty of them, and each one has a name: *happy*, *skeptical*, *almost*, *proud*. A skill just says the name. It has no idea what the face looks like.

That's clever! Because then the same skill also works on an Emkay with cat's ears, on one with a big screen, and on one that hasn't been invented yet.
:::

## Not everybody sees the same

Here is something real designers think about every day:

- Some people can't see the screen. So never let the face be the *only* one who tells the news. Say it as well.
- Some people can't hear the voice. So show it, too.
- Some people can't tell red from green. So don't make *right* and *wrong* the same face in two colours.

A thing that works for them nearly always gets better for everybody. You have used one today, probably: subtitles.

:::hood
What does the skill really send? A small note, with a name on it and a few words in it:

```python
Message("ovos.face.expression", {"name": "wink", "seconds": 1.5})
```

Remember that note. In chapter 9, you are going to send one *yourself*, without any skill at all.
:::

:::mission
- ⭐ **Easy:** Go back to your quiz, and give Emkay a face for *right* and a face for *wrong*. Which wrong face is kind? Which one is mean?
- ⭐⭐ **Harder:** Make Emkay fall asleep. How do you show that with faces, before it says anything?
- ⭐⭐⭐ **Boss level:** A play with two actors. Emkay talks to itself, and it changes face each time the other one speaks. Can your family tell who is who with their eyes closed? What about with the sound off?
:::

## What you can do now

- play several faces in a row, and time them
- change the whole face, and give it back
- think about somebody who can't see it, or can't hear it

And now, we have a mystery to solve.
