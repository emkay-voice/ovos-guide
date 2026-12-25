# 3. What do you want?

These four sentences have hardly a word in common:

- *set a timer for ten minutes*
- *tell me when ten minutes have gone*
- *the pasta needs ten minutes*
- *don't let me forget the pasta*

But they want the same. And these two have nearly every word in common:

- *set the timer*
- *set the table*

They don't want the same at all.

So looking at the words isn't enough, and *not* looking at the words is impossible, because there isn't anything else. What do you do?

## The wish has a name

In OVOS, what you want is called an **intent**. Not the sentence, but the wish behind it. Setting a timer is one, and it's called `create_timer`. All the sentences that mean it belong to that one name.

:::word intent
What somebody wants, no matter how they say it. An assistant doesn't look for the right *sentence*. It looks for the right *intent*.
:::

Now, somebody has to tell the computer which sentences belong together. In OVOS, each skill brings a list. This is the beginning of the real one from the skill that has the timers:

```
(set|create|start|add) a (timer|countdown) [for {duration:duration}]
new timer [for {duration:duration}]
(set|start|make) a {duration:duration} timer
timer [for] {duration:duration}
in {duration:duration} let me know
```

It isn't a programming language, only a quick way of writing many sentences at once:

| You see | It means |
|---|---|
| `(set\|create\|start)` | one of these |
| `[for …]` | this bit may be missing |
| `{duration}` | a hole: anything can go in here, and we want to know what |

The first line alone is eight sentences, or sixteen if you count those without the time. With a few lines like that, you have hundreds.

## Three ways of choosing

You'll never think of everything somebody might say. So how do you match a sentence that *isn't* on the list? There are three quite different kinds of answer, and OVOS uses all of them, one after the other.

**Is it exactly there?** Compare it with the list, word by word. That's quick, and when it says yes, you can count on it. But *would you mind setting a timer* isn't on anybody's list.

**Does it look like one of them?** Now the computer *learns* from the examples. It sees that *timer*, *set* and *minutes* often turn up together, and gives every intent a score. *Would you mind setting a timer* gets a good one. (So does *I hate it when you set a timer*. Hmm.)

**Does it mean something similar?** Here each word is turned into a point on an enormous map, where words that are used in the same way lie close together. *Kettle* is near *tea*. *Wake me up* is near *alarm*, though they don't share a single letter of any importance.

The further down you go, the more it understands, and the more often it's wrong. So it asks in that order: the careful ones first.

:::try
In [Emkay](https://app.emkay.ai), say *wake me up on tuesday at two*. Look at the X-ray, and open *Understood*. When I did it, the exact ones and the ones who look for likeness all said no, and it was the map that got it.

Then say something that's *about* a timer, but doesn't want one: *my timer is broken*. What happens?
:::

## It never says "I don't know what you mean"

Well, it does. But think about what that means. It doesn't mean *I have understood this sentence, and it makes no sense*. It means *nobody's score was high enough*.

A small child does it differently. If you say *can you put the zorp in the oven*, she will say **what's a zorp?** She has understood everything *except* the zorp, and she knows exactly what she's missing. Getting a computer to do that is still hard.

:::hood
Then who decides, when two skills both want the sentence? That's a story of its own, with doors, queues and a referee. It's called the *pipeline*, and there's a chapter about it in [the big book](https://emkay.ai/ovos-guide/universe/03-understanding.html).
:::

## The riddle

You come home. Somebody in the family says, without looking up: *"It's cold in here."*

What do they want? How many different things can it be? And how did you know which one it was?

## Look it up

[Understanding, in the big book](https://emkay.ai/ovos-guide/universe/03-understanding.html) ·
[How the lines are written: INTENT-1](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-1.md) ·
[The timer skill's sentences](https://github.com/OpenVoiceOS/ovos-skill-alerts/blob/dev/locale/en-US/intent/create_timer.intent)
