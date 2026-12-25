# 3. When have you finished?

It's awake. It's heard its name. Now it's holding the pencil and writing down every dot you send it.

When should it stop?

You'd think that this was the easy bit. It's one of the hardest in the whole book.

## The polite one and the rude one

People do it all the time without thinking. You can hear from the tune when somebody's nearly done. You can see it, because they look at you. And if you get it wrong, you both start at once, and somebody says *no, you go*.

The gadget doesn't have the tune, and it can't see you. It has a clock. **When it's been quiet for a while, you've finished.**

How long is a while? In OVOS and in Emkay, it's **seven tenths of a second**.

Try to say this with a break in it:

> Set a timer for … *(let me see, how long do eggs take?)* … ten minutes.

<audio controls preload="none" src="sounds/pause.mp3"></audio>

This is what that sounds like as a line, and I've painted the first seven tenths of the silence:

![A wobbly line, then a flat stretch, and then a second wobbly bit. The first part of the flat stretch is painted pink, and it says 0.7 s.](../images/pause.svg "full")

Where the pink stops, it has put the pencil down. The ten minutes are out there on the right, and nobody heard them. This is what it got:

<audio controls preload="none" src="sounds/cut.mp3"></audio>

I gave that to something that writes down what it hears. It wrote:

```
Set a timer for...
```

It even put the three dots there. It could hear that you weren't done. But that isn't its job, and nobody asked it.

## So wait a bit longer?

Of course we could. Let's say two seconds. Then you've got time to think about eggs.

But now you have to wait two seconds **every single time**. You say *what time is it*, and then there's … … nothing. And you think it hasn't heard you, so you say it again, just as it's about to answer.

Try to count: *one, and, two*. That's how long. It's a very long time when you've asked somebody a question.

So it's another of those knobs. Turn it one way, and it interrupts. Turn it the other way, and it's slow. Seven tenths is somebody's best guess at how long a person can be bothered to wait.

And it isn't the same for everyone. If you're four, or eighty-four, or if words don't always come when you call them, or if you're speaking a language you've only just started on, then seven tenths of a second is nothing at all.

:::try
Ask [Emkay](https://app.emkay.ai) *what is seven … times eight*, with a break in the middle. Begin with a very short one, and make it a little longer each time.

When does it cut you off? Now say it all in one breath, but **think first**. That's the trick that all of us with a gadget in the kitchen have learned. We've been trained.
:::

## What is quiet?

There's one thing more. How does it know that it's *quiet*? There's a fridge. There's a road. There's somebody else who's talking.

Emkay does something quite simple. In the first three tenths of a second, it listens to **the room**. Then it says: *anything that's three times as loud as that is a person.* So a fridge is no problem, because the fridge was there from the beginning.

But a dog is. A dog is three times as loud as the room, and so a dog is a person.

On a bigger gadget, there's a cleverer one. It has listened to a lot of people, and a lot of dogs, and it doesn't ask *how loud is it?* but *does it sound like somebody speaking?* It isn't fooled by the vacuum cleaner. But your uncle, who's telling a story behind you, is somebody speaking. So it goes on writing until he's done.

That's why there's also a clock for the whole thing. **After ten seconds, it stops, whatever happens.** Otherwise it would still be sitting there on New Year's Eve.

:::word VAD
*Voice activity detection*: the part that says *somebody's speaking now* and *now they aren't*. It doesn't know what they say. It only knows that they do.
:::

## A better way?

What if it could hear that you weren't done, as you'd do? *Set a timer for* can't be the end of anything. The one who wrote the three dots could tell.

There are people working on just that. It's hard, because then the clever one has to listen all the time you speak, and not only afterwards.

And there's another way, which is cheaper and very human. When it *knows* that you'll need to think, it can wait longer. If Emkay's asked you a question, in a quiz or a game of chess, it can keep its ears open for a late answer, and say something like *take your time*. That isn't clever. It's just good manners.

:::hood
In `mycroft.conf`, it's called `silence_end` under `listener`, and it says `0.7`. The ten seconds is `recording_timeout`. If somebody in your house needs more time, those are the ones to turn. It's one of the kindest settings there is.
:::

## Look it up

[The listener, in the manual](https://openvoiceos.github.io/beta-technical-manual/speech-service/) ·
[Patient listening, for games and quizzes](https://github.com/emkay-voice/ovos-patient-listening) ·
[Turn-taking, or how people do it](https://en.wikipedia.org/wiki/Turn-taking)
