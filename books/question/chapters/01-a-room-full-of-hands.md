# 1. A room full of hands

There are forty-seven skills in the room. You say:

> what time is it

You might imagine a clerk with a big book, who looks up the right one. That isn't how it's done. Nobody in the room knows what all the others can do. New ones come in through the door every week, and somebody in Portugal has just made one that nobody has ever seen.

So what happens is this. Somebody stands up at the front, and asks:

*"Is anybody **sure** that this one is theirs?"*

## The queue

That somebody is called the **pipeline**, and it's the most important thing in OVOS that you never see. It's a list of questions, asked one after the other. As soon as somebody says yes, it's over. The rest are never asked.

This is a real one, from the [Emkay](https://app.emkay.ai) I have running beside me as I write. I've put my own words on the right:

| | Stage | The question it asks |
|---|---|---|
| 1 | good manners | none at all: it only listens for *please*, and never takes anything |
| 2 | stop, high | is it *stop*? |
| 3 | reading, high | are we in the middle of a book? |
| 4 | converse | is somebody **waiting for an answer** right now? |
| 5 | music and media, high | is it something to play, for certain? |
| 6 | the teachers, high | is it one of the teachers' lessons? |
| 7 | padatious, high | does it look **very** much like a sentence we've been given? |
| 8 | m2v, high | does it *mean* nearly the same as one? |
| 9 | fallback, high | does one of the early guessers want it? |
| 10 | adapt, high | are the right **keywords** in it? |
| 11–15 | stop, teachers, adapt, reading | the same again, if you aren't so strict |
| 16 | the encyclopedia | is it something I have an article about, **right here**? |
| 17 | common query | **everybody:** does anyone know anything about this? |
| 18–19 | fallback, medium and low | would *anybody* like to have a go? |

Nineteen stages. For *what time is it*, it was over in less than a tenth of a second, at number seven.

:::word pipeline
The order in which OVOS asks who can answer. Each stage is a plugin, so it can be taken out, moved, or swapped for another one. The words *high*, *medium* and *low* say how sure it must be before it says yes.
:::

## Why not just take the best?

You may be thinking: why this queue? Why not ask *everybody*, and take the one with the highest score?

It's a good idea, and it falls over at once. Try this:

> stop

If you shout *stop*, it's because something has to stop. The music is too loud. The timer is ringing, and the baby has just gone to sleep. You don't want to find out that a quiz skill was 94 % sure you were answering *"What does a red traffic light mean?"*, and that the stop skill was only 91 %.

*Stop* isn't in front because it's cleverer. It's there because **it costs so much if it's wrong.** So the order isn't only about who is likely to be right. It's also about what matters most.

And then there's number four. If somebody has just *asked* you something, then the next thing you say is most likely the answer. That's why *converse* gets its turn before anybody has begun to look at the words. It's polite. It can also go badly wrong, as you'll see in chapter 3, where I ask about a monster in the fridge and get the end of a joke.

## Look for yourself

You don't have to take my word for any of this. In the terminal, there's a command for it:

```
$ xray "roll a die"
💬 “roll a die”  en-US
    0.05s  🎯 skill-ovos-randomness.openvoiceos → roll_single_die  (ovos-padatious-pipeline-plugin)
    0.05s  ▶ RandomnessSkill.handle_roll_single_die
    0.08s  🗣 “You rolled a 6”
    0.41s  ✓ done
```

It says *who* took it, and in brackets *which stage* it came from. And here's one that nobody wanted:

```
$ xray "is there a monster in the fridge"
💬 “is there a monster in the fridge”  en-US
    0.40s  🎯 ovos-skill-fallback-unknown.openvoiceos  (ovos-fallback-pipeline-plugin)
    0.44s  🗣 “Sorry, I didn't catch that.”
```

It went all the way down through the queue. Everybody shook their heads. At the very back there's a skill that always says yes, and the only thing it can do is to say sorry.

(Look at the time. It took eight times as long to find out that nobody knew, as it did to find somebody who did. It's always like that.)

:::try
Start [the book's Emkay, with a terminal](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/question/profile/who-gets-the-question.json), and see what the queue looks like in yours:

```
ovos-config get intents.pipeline
```

Then find one sentence for each of these: one that's taken by **padatious**, one by **m2v**, one by **the encyclopedia**, and one that nobody wants. *Who was Ada Lovelace* is a good place to begin.

The cases are in there too. Type `ls scripts`, and you'll see one for each chapter that has a skill in it. They write the skill in your home folder and start it, so you can take it apart.
:::

## The case

Every chapter in this book has a case in it. This is the first, and it's an easy one.

I made a skill that rolls a die. It had just one sentence, *roll a die*. I tried it. It worked! I got a number, every time.

After a while I noticed something. I had written that it should say *"You rolled {number}!"* What I heard was *"5"*. Just like that. And sometimes *"You rolled a 6"*, with an *a* I had never written.

:::break The stolen die
Look at the X-ray above, and find out what had happened.

Then think of three ways to solve it. (One of them is to change the sentence. One of them is to change the queue. And one is to ask yourself if the world needed another skill that rolls dice.)
:::

They had *both* put their hands up. They both had the same sentence, word for word, and both were completely sure. So who gets it? It can't be the best, because they're equally good. It's something as silly as who was first in the room.

That's the kind of thing this book is about. It isn't the difficult sentences that are difficult. It's the ones that two people understand perfectly.

## Look it up

[Understanding, in the big book](https://emkay.ai/ovos-guide/universe/03-understanding.html) ·
[The pipeline, in the manual](https://openvoiceos.github.io/beta-technical-manual/building-your-pipeline/) ·
[PIPELINE-1, the specification](https://github.com/OpenVoiceOS/architecture/blob/dev/pipeline-1.md) ·
[ovos-xray](https://github.com/emkay-voice/ovos-xray)
