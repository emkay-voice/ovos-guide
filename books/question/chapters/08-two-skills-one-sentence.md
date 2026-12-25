# 8. Two skills, one sentence

We still have a die lying from chapter 1.

I'd made a skill that said *"You rolled {number}!"* and what I heard was *"5"*. There was another skill, one that had been there all along, that knew *roll a die* too, word for word. They were both completely sure. And I said that it was decided by something as silly as **who was first in the room**.

That's a bold thing to say. So let's test it.

## The experiment

```
bash ~/scripts/08-dice.sh
```

I've given my skill a *Tadaa!*, so that you can hear who's who.

```
  you:   roll a die
  Emkay: You rolled a 6
         (skill-ovos-randomness.openvoiceos)
```

No *tadaa*. It's the other one, as usual. I asked five times. It was the other one five times.

Now I send the other one out of the room, and ask it to come straight back in:

```
emkay skills disable skill-ovos-randomness.openvoiceos
emkay skills enable skill-ovos-randomness.openvoiceos
```

Nothing's changed. It's the same skills, the same sentences, the same queue. Only now, *mine* was there first.

```
$ xray "roll a die"
    0.57s  🎯 ovos-skill-dice.guide → roll  (ovos-padatious-pipeline-plugin)
    0.57s  🗣 “Tadaa! You rolled 3!”
```

*Tadaa.*

I did it twice, on two different Emkays, and it went the same way both times. So it's true, and I don't like it. It means that it can work for a whole year, and then one day it's the other one, because somebody updated something and they came in in a different order. And nobody's **done** anything wrong.

:::word conflict
Two skills that are equally sure about the same sentence. It isn't an error, so there's no message. It's just decided by something that nobody decided.
:::

## Who's in the wrong?

Nobody! That's what makes it so irritating. *Roll a die* is what people say. You'd be silly not to have it. The other one would be silly not to have it.

When there were ten skills, you could keep it in your head. Now there are hundreds, made by people who've never met. The good sentences are taken, and they're taken **because** they're good.

## Four ways out

:::break Two dice
Before you read on: you've got a skill that people like, and its best sentence is taken. What do you do? Find as many ways as you can. Mind that there are three people who can do something: the one who made the skill, the one who made the *other* skill, and the one who's got them both at home.
:::

**1. Say something else.** This is the first thing to try. *Roll my lucky die. Roll two dice. Roll a die for the dragon.* If your skill does something that the other one doesn't, then **that's what should be in the sentence**. And if you can't find anything … see number 4.

**2. The one who lives there decides.** It's their house. They can turn off the one they don't like:

```
emkay skills disable skill-ovos-randomness.openvoiceos
```

On a device, you do it in `mycroft.conf`, with `blacklisted_skills`. And you can even do it with a single sentence from a single skill, so that the rest of it stays: that's called `blacklisted_intents`.

**3. Talk to each other.** The other skill's got a name, and a page on GitHub, and there's somebody behind it. *Hi, we've both got "roll a die". Yours does coins too, and mine does dragons. What do we do?* I've done that a few times. It's gone well every time. ([The GitHub book](https://emkay.ai/ovos-guide/pull-request/) is about how you do it, if you've never tried.)

**4. Don't make it.** I said it in chapter 1, and now you know why. If there's one already, and yours does the same, then the kindest thing may be to make *that one* better. One good die is worth more than two that fight.

## Find it before the others do

You can't see a conflict by looking at your own skill. You have to stand in the room with the others.

So there are people who write down, for every skill, the sentences that it **must** get:

```
roll a die              → the die
what's the weather like → the weather
```

And then they let a machine say them all to an OpenVoiceOS with *all* the skills in it, again and again. If there's a sentence that used to go to the die, and now ends up somewhere else, somebody gets a message, before it's reached the kitchen.

They're called **golden utterances**. Emkay has them. It says several hundred things to itself, in thirteen languages, every time something's been changed.

:::try
Make a list like that for a skill you like, with five sentences that it simply *must* get. Say them all with `xray`, and tick them off.

Then install a new skill, and go through the list again. That's a whole test, and it takes two minutes.
:::

## Once more, with the other hand

There's a small comfort. The more precisely you say something, the fewer there are who can want it.

*Roll a die* belongs to everybody. *Roll a die for the dragon* belongs to you. And the one who's got your skill at home learns it in no time, if it's worth saying.

So when you find a sentence for your skill, don't just ask: *is this what people would say?* Ask as well: **who else would think it was theirs?**

## Look it up

[How to say no to a skill, in the manual](https://openvoiceos.github.io/beta-technical-manual/session/) ·
[Does it work? in the big book](https://emkay.ai/ovos-guide/universe/10-does-it-work.html) ·
[What did they say, and who took it?](https://openvoiceos.github.io/beta-technical-manual/debugging-intent-matching/) ·
[All the skills we know of](https://emkay.ai/klondike/)
