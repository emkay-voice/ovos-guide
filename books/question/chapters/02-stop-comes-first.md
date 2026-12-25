# 2. Stop comes first

> when does the bus stop

That's a perfectly good question. Somebody's standing with one shoe on, and wants to know if there's time for the other.

I said it to Emkay, and it went quiet. If there'd been music on, that would have gone quiet too. I didn't get to know anything about a bus.

```
$ xray "when does the bus stop"
💬 “when does the bus stop”  en-US
    0.63s  🎯 ovos-stop-pipeline-plugin → global_stop  (ovos-stop-pipeline-plugin)
   → taken by ovos-stop-pipeline-plugin  · 0.68s
```

`global_stop`. It couldn't have put it more clearly.

I was in a good mood by now, so I tried *don't stop me now*. It stopped. And *how do I stop hiccups?* It stopped that too. (Not the hiccups.)

## Is it stupid?

It's tempting to say so. But think about what it's for.

It's three in the morning. Something's ringing. You're half asleep, and you say *stop*. Or *oh stop it*. Or *would you please just stop that*. Or something that isn't even a sentence, but there's a *stop* in the middle.

If it doesn't work then, you'll never forgive it. And if, once in a while, it falls silent because you asked about a bus? You shrug, and ask again.

So somebody has weighed the two mistakes against each other, and decided: **better to stop once too often.** I think they're right. But every time you decide something like that, somebody's standing at the bus stop.

:::word global stop
*Everybody, be quiet.* An ordinary stop goes to **one**. It's only when there's nobody in particular to stop, or when you say something like *stop everything*, that all of them get it.
:::

## Who should stop?

When you say *stop*, and several things are going on, which one do you mean?

Nearly always, it's **the last one**. So OVOS keeps a list of who's been busy, with the latest at the top. Then it goes down through it, and asks: *can you stop something?* The first one that says yes gets it. The others carry on.

That's why you can have a timer ticking and music playing, and say *stop*, and it's the music that stops, if that was the last thing you asked for.

But they have to say *yes* themselves. If your skill does something that takes time, then **it's your job to know how to stop it**. There are two small functions for it:

```python
def can_stop(self, message):
    return self.is_playing

def stop(self):
    self.is_playing = False
    return True
```

The first one says *yes, I've got something that can be stopped*. The second one does it. In the next chapter you'll meet a skill that forgot.

## Twice in the queue

Look back at the queue in chapter 1. *Stop* is there twice: at number 2 and at number 11.

At **number 2**, it's strict. It has a small list of sentences, *stop*, *stop that*, *stop what you're doing*, and it only takes them if they're on the list, word for word.

At **number 11**, it's easy-going. If there's a *stop* somewhere in there, that may do.

And between those two are all the others who are sure. That's quite clever. *Stop the timer* has the word *stop* in it, but it never gets as far as number 11, because the timer skill has taken it on the way:

```
$ xray "stop the timer"
    0.81s  🎯 ovos-skill-alerts.openvoiceos → cancel_alert  (ovos-m2v-pipeline)
    0.83s  🗣 “Cancelling the timer called set.”
```

(A timer *called set*? It's got that from *set a timer*. There's always one more thing to put on the list.)

So **anybody who's sure gets in front of the easy-going one.** Keep hold of that. It's the key to the case.

:::try
Which of these stop everything, and which don't? Guess first.

```
xray "stop"
xray "could you please stop that noise"
xray "stop talking"
xray "i can't stop laughing"
```

And one for the advanced: say *what time is it*, and then *when does the bus stop*. Then start a new Emkay, and say it as the very first thing. Is it the same both times? It wasn't in mine.
:::

## The case

We can do better than shrugging, for we can make a skill. This one knows when the bus goes:

```
bash ~/scripts/02-bus.sh
```

It has three sentences:

```
when does the bus leave
when does the bus go
when is the next bus
```

The first question goes fine. *Ten past. It is always ten past.* Then the script asks when the bus **stops**. And there it is again: silence.

:::break The bus that wouldn't stop
It has to be able to answer *when does the bus stop*. You mustn't touch the queue, and you mustn't touch *stop*.

You need one line. In which file, and why is it enough?
:::

It's in `bus.intent`:

```
echo "when does the bus stop" >> ~/bus/ovos_skill_bus/locale/en-US/bus.intent
emkay skills load ~/bus
```

```
$ xray "when does the bus stop"
    0.04s  🎯 ovos-skill-bus.guide → bus  (ovos-padatious-pipeline-plugin)
    0.05s  🗣 “Ten past. It is always ten past.”
```

Now the skill is **sure**. It's got the sentence word for word, so it's taken at number 7, and the easy-going one at number 11 is never asked.

But don't be too pleased with yourself. Then I asked *when will the bus stop here*. It stopped.

It's not on the list, you see. The words that are dangerous to others are the ones you have to be extra careful to write down in **all** the ways people say them. If your skill is about buses, full stops, or how to stop smoking, you've got work to do.

## Look it up

[Stop, in the manual](https://openvoiceos.github.io/beta-technical-manual/stop-pipeline/) ·
[STOP-1, the specification](https://github.com/OpenVoiceOS/architecture/blob/dev/stop-1.md) ·
[The words it listens for](https://github.com/OpenVoiceOS/ovos-core/tree/dev/ovos_core/intent_services/locale/en-us) ·
[Sentences that work](https://emkay.ai/ovos-guide/universe/05-a-skill-in-twenty-lines.html)
