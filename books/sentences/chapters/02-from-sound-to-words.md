# 2. From sound to words

Say this out loud: *ice cream*. Now say: *I scream*.

There's no difference. Or there is, but it's so small that you only hear it because you know which one you meant.

This chapter is about the first thing that can go wrong, before anybody has begun to understand anything.

## There are no gaps

When you read, there are spaces between the words. When you listen, you think there are, too. There aren't. People who speak a language you don't know seem to talk terribly fast, without ever taking a breath. They don't. You just can't hear where one word stops, because *nothing
stops there*. You put the gaps in yourself, with the words you know.

A computer has to do the same. It gets a long wobbly line, and has to decide where to cut. It's done by a **speech recogniser**, a program that has listened to thousands of hours of people talking, with what they said written beside it. For each little slice of sound it guesses: what's
the most likely thing somebody said here?

It doesn't write what it heard. It writes what it *believes*.

:::word speech to text
Often just **STT**. The part of an assistant that turns sound into words. There are many different ones, some small and quick, others big and slow, and you can swap them. In Emkay, it's in your own browser.
:::

## Two, to, too

In English there are three words that sound exactly the same: *two*, *to* and *too*. Our sentence has one of them in it. How does the recogniser know that you didn't say *Tuesday at too*?

It has never heard anybody say *at too*. It has heard *at two* ten thousand times. So it picks that one.

It's a good trick, and mostly it's right. But notice what it means: **it's better at hearing ordinary things than strange ones.** If you've made a skill called *Zorp*, it has never heard about it, and will write *sorb*, or *stop*, or *soap*. People with unusual names know all about this.

:::try
Turn on the microphone in [Emkay](https://app.emkay.ai), and say something nobody has ever said before. *My aunt is a purple trombone.* Then look at the X-ray, under *Heard*. How many of the words came through?

Then say something quite ordinary, just as fast. You'll see the difference.
:::

## What gets lost

Look at what is left when the recogniser has done its job:

> set a timer for tuesday at two

The full stop is gone. So is the capital letter. And so is a great deal more:

- **How you said it.** *Great.* Happy or cross? It's the same five letters.
- **Which word you leaned on.** *I didn't say* she *took it. I didn't say she* took *it.* Two quite different quarrels.
- **The question mark.** *You're coming?* and *You're coming.* are only a melody apart.
- **Who said it.** You, or somebody on television.

All that goes in the bin before the *understanding* has even begun. When somebody complains that an assistant is a bit slow in the head, remember that it's working from a very thin piece of paper.

:::break
Say a sentence where it really matters where the pause is. A famous one is: *Let's eat, Grandma.*

Without the comma, it's a rather different dinner. Can Emkay hear the comma? Why should it want to?
:::

## Writing it the way they expect

There's one more thing here, and it's going to matter in chapter 5. Say *twenty-five past ten*. Should the recogniser write:

- twenty-five past ten
- 25 past ten
- 10:25

They're all right! Different recognisers do it in different ways, and the next one in line has to cope with all of them. In Danish it gets worse still, because there you can say 43 in one breath, and it may be written as *43*, as *treogfyrre*, or as *tre og fyrre*. It looks like a small thing. You'll see.

## The riddle

Try this one on a friend, out loud, and let them write it down:

> *There are three /tuː/s in English.*

How do you spell the sound in the middle? *Two*? *To*? *Too*?

You can say that sentence. You can hear it, and it's true. But you can't *write* it. And a computer that only ever sees writing will never know what the fuss was about.

## Look it up

[Ears and a voice, in the big book](https://emkay.ai/ovos-guide/universe/12-ears-and-a-voice.html) ·
[STT plugins](https://openvoiceos.github.io/beta-technical-manual/stt-plugins/)
