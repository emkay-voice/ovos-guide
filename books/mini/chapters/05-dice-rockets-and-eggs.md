# 5. Dice, rockets and eggs

Three small skills in one chapter. The first one doesn't know what is going to happen. The second does the same thing again and again. The third waits.

## A lucky die

A computer does exactly what you tell it. Every time. So how can it roll a die?

It has a block for that. It's in the drawer **Numbers**, and it is called **random integer from … to …**. An *integer* is a whole number, one without any crumbs after it.

![When someone says roll my lucky die: set number to a random integer from 1 to 6. Say You rolled {number}!](../images/c_die.png)

:::try
*roll my lucky die*. Again. And again. Do you get more sixes than ones?

Write down twenty rolls. Then ask yourself: how would you find out if a die is *cheating*?
:::

:::break
Change the 6 to a 1000. Is it still a die?

Now change the first number to 6 too. That's a very lucky die. (Don't play for sweets with somebody who can program.)
:::

(Why *my lucky die*, and not just *roll a die*? Try it, if you like. Something strange happens. We will solve that mystery in chapter 7.)

## Lift off

Here is the boring way to count down from five: five **say** blocks. Here is the boring way to count down from a hundred: no, thank you.

When something happens many times, you use a **loop**. It's in the drawer **Repeat**, and it's called **repeat**:

![When someone says count down: set number to 5. Repeat 5 times: say number, change number by minus 1. Then say Lift off!](../images/c_count.png)

What's in the green block's mouth is done five times. *Lift off!* is under it, not in it, so that is only said once.

:::try
*count down*. Do it with your arms over your head. It helps.
:::

:::word loop
Something a program does over and over. Your heart is a loop. So is the week.
:::

:::break
Put *Lift off!* **inside** the loop. Read it out loud first, and guess what Emkay is going to say. Were you right?

Then remove **change number by -1**. Poor rocket.
:::

## The egg

A boiled egg needs about seven minutes. You are very likely to forget it, because seven minutes is precisely the time it takes to find something more interesting.

In the drawer **Time and date**, there is a block called **In … minutes**:

![When someone says boil an egg: say OK. I will tell you when it is done. In 1 minutes: look surprised for 3 seconds, and say The egg is done! Run!](../images/c_egg.png)

While you test it, use *1* minute. Nobody wants to wait seven minutes to find out they've made a mistake.

:::try
Say *boil an egg*. While you wait, ask Emkay for something else. *What time is it?* It answers!

It isn't standing there, staring at the clock. It has put a note on the wall that says *wake me in one minute*, and gone off to do other things.
:::

:::word event
Something that **happens**, and that a program can react to. Somebody says something. Time runs out. A button is pressed. Nearly every program you know sits and waits for events, most of the time. So does a goalkeeper.
:::

:::hood
The rocket, tidied up a little:

```python
self.number = 5
for count in range(5):
    self.speak_dialog("say_1", {"number": self.number})
    self.number = self.number - 1
self.speak_dialog("say_2")
```

See how some of the lines are pushed to the right? That's how Python knows what is *inside* the loop. On the blocks it's the green mouth. In Python it's the empty space. (Yes, in this language the **nothing** means something.)
:::

:::mission
- ⭐ **Easy:** Make a coin. Hint: a coin is a die with two sides. Then use **if** so Emkay says *heads* or *tails*, and not a number.
- ⭐⭐ **Harder:** Let people choose their egg. *Ask* if it should be soft or hard, and use a different number of minutes.
- ⭐⭐⭐ **Boss level:** Guess a number. Emkay picks one from 1 to 20 and keeps it secret. You guess, and it says *higher* or *lower* until you get it. You need a box, a loop **and** an if. When you've made this one, you can make almost any game.
:::

## What you can do now

- let the computer **surprise** you
- do something many times with a **loop**
- make something happen **later**

Now Emkay can say a lot of things. It's time it *looked* like it meant them.
