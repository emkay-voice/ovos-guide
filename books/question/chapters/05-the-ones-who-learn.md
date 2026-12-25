# 5. The ones who learn

> why is the sky blue

*It's currently clear sky and -6.0 degrees celsius.*

Yes. That's *why*.

I've collected a few of these. They're all from the same evening, and I haven't changed a word:

| I said | Emkay |
|---|---|
| calculate the square root of nine | *one, two, three, four, five, six, seven, eight, nine* |
| I need a number between one and six | *one, two, three, four, five, six* |
| what's the temperature of the sun | *It's currently -6.0 degrees celsius.* |
| what did you have for breakfast | *I just said, nine* |

It's as if there's somebody in there who's heard every word, and understood none of them. And yet … there's something about them, isn't there? A number between one and six. It *did* say them. All of them.

## m2v: what does it look like?

They've all got the same name in brackets: `ovos-m2v-pipeline`. That's number eight.

It doesn't look at the letters. It has a big map, where every word has a place, and words that are used in the same way lie close to each other. *Hot* and *warm* are neighbours. *Volume* and *louder* are in the same street. *Sky* lives right beside *cloud* and *rain*.

When you say something, it finds the place on the map that your sentence points to. And then it looks at which of the skills' sentences is **nearest**.

*Why is the sky blue* ends up in the middle of the weather. *Number, one, six* ends up beside *count from one to six*. *Calculate … nine* is close by as well.

So it isn't talking nonsense. It's in the right **neighbourhood**. It's just rung the wrong doorbell.

:::word embedding
A sentence turned into a place on the map: a long row of numbers. Two sentences that mean nearly the same get nearly the same numbers. Finding the nearest is something computers are very good at. Finding out if the nearest is **near enough** is the hard part.
:::

## What it's good for

Why put up with it? Because of these. Not one of them is in the skills' own sentences:

| I said | Taken by |
|---|---|
| have you got the time | the clock |
| do you know if it is late | the clock |
| what is the time right now my good friend | the clock |
| will I need an umbrella | the weather |
| could you please stop that noise | the volume, which went quiet |

Read number four again. There isn't one word about weather in it. Nobody's written down that umbrellas have to do with rain. It just knew the neighbourhood.

And here's one more, for the balance:

> how late is it

*I don't understand, but I'm learning new things every day.*

That's how you ask what time it is in German and in Dutch, word for word. It got *do you know if it is late*, but not that one. There's no telling. You have to try.

## The two kinds of mistake, again

If you've read about the wake word in [the voice book](https://emkay.ai/ovos-guide/voice/02-hey-that-is-my-name.html), you'll know this one. It's got a number for how sure it has to be. Turn it up, and it lets go of the square root, and also of the umbrella. Turn it down, and it takes them both.

You can't have the umbrella without the odd blue sky. That's what it costs to have somebody who's willing to **guess**.

But you can decide *when* it gets to guess. It stands **behind** Padatious. If somebody's got the sentence word for word, it's never asked. And that's the whole trick for the case.

## The case

:::break A number between one and six
*I need a number between one and six* should roll the die, and not count.

You've got the dice skill from chapter 1. You've seen the bus in chapter 2. You know what to do.
:::

```
echo "i need a number between one and six" >> ~/dice/ovos_skill_dice/locale/en-US/roll.intent
emkay skills load ~/dice
```

Now Padatious is sure, at number seven, and the guesser at number eight stays on its chair.

Did you spot what's really going on here? **You don't argue with a guesser. You give somebody else a better reason.** You can't get at the counting skill, and there's nothing wrong with it. It didn't ask for that sentence. But every time somebody writes down one more sentence, properly, there's a little less left to guess about.

So the next time your assistant says something silly, write it down. Not to laugh at it. (Well. That too.) It's just told you which sentence is missing.

:::try
Be the one who guesses. Here are three sentences. In my Emkay, m2v took **one** of them, and nobody wanted the other two. Which one was it, and who got it? Write it down before you try.

```
xray "it is far too loud in here"
xray "wake me when the bread is done"
xray "my feet are cold"
```

And then find one of your own, where it's clever, and one where it's really, really wrong. Send me the second one.
:::

## Look it up

[m2v, in the manual](https://openvoiceos.github.io/beta-technical-manual/m2v-pipeline/) ·
[Words as places on a map](https://en.wikipedia.org/wiki/Word_embedding) ·
[Model2Vec, which it's built on](https://github.com/MinishLab/model2vec)
