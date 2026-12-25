# 9. Building your own queue

You know them all by now. The one who's afraid of stopping too late. The one in the middle of a joke. The exact one, the one who guesses, the ones with slips of paper, and the one who says forty-two.

And the queue they're standing in is just **a list**. It's written in a file. You can move them around.

## What if we sent the guesser home?

Let's take the one who's made the most noise in this book: `m2v`, who thinks that the square root of nine is a nursery rhyme. Do we need it?

I've made twelve sentences. We'll say them twice. First as it is:

```
bash ~/scripts/09-queue.sh
```

And then with `m2v` taken out:

```
bash ~/scripts/09-queue.sh m2v
```

:::break Guess first
Here are the twelve. For each of them: does it get better, worse, or stay the same when the guesser's gone? Put a mark by each, and then look down.

*what time is it · have you got the time · do you know if it is late · will I need an umbrella · turn the volume up a little bit · stop the timer · could you please stop that noise · why is the sky blue · what's the temperature of the sun · calculate the square root of nine · what did you have for breakfast · who was Ada Lovelace*
:::

This is what I got:

| | With the guesser | Without |
|---|---|---|
| what time is it | ✓ | ✓ |
| have you got the time | ✓ | *I don't understand* |
| do you know if it is late | ✓ | *I don't understand* |
| will I need an umbrella | ✓ *no, clear sky* | *I don't know what that means* |
| turn the volume up a little bit | *please rephrase* | *please rephrase* |
| stop the timer | ✓ | … went quiet, and a timer would have ticked on |
| could you please stop that noise | ✓ | … went quiet |
| why is the sky blue | ✗ −6 degrees | *I'm not sure* |
| what's the temperature of the sun | ✗ −6 degrees | *I can't help you with that* |
| calculate the square root of nine | ✗ one, two, three … | *I'm not sure I understood you* |
| what did you have for breakfast | ✗ *I just said, nine* | *I'm not sure how to answer that* |
| who was Ada Lovelace | ✓ | ✓ |

Look at the bottom half first. **All** the silly answers have gone. Four out of four. It's become a serious assistant that knows its limits.

And then look at the top half.

That's what it cost.

I sat looking at that table for quite a while. There isn't a right one there. There's one that's helpful and says something silly now and then, and there's one that's never silly, and doesn't help you if you put it a little differently. **Which one would you rather live with?**

(And then there's *turn the volume up a little bit*, which neither of them got. You know what's missing there. It's a line in a file.)

## Where the list is

In the script, it's changed for a little while only. The next time Emkay starts, everything's as it was. That's a good way to try things.

If you want to keep it, it goes in `mycroft.conf`:

```json
{
  "intents": {
    "pipeline": [
      "ovos-stop-pipeline-plugin-high",
      "ovos-converse-pipeline-plugin",
      "ovos-padatious-pipeline-plugin-high",
      "ovos-adapt-pipeline-plugin-high",
      "ovos-common-query-pipeline-plugin",
      "ovos-fallback-pipeline-plugin-medium",
      "ovos-fallback-pipeline-plugin-low"
    ]
  }
}
```

Two things that I found out the hard way:

- **Write the whole list.** It isn't added to the old one. It *replaces* it. The one up there can't play music, for instance: I left that one out.
- **Start it again afterwards.** I changed the file, asked, and got precisely the same answers as before. I'd nearly written here that it didn't matter which queue you had.

:::hood Why it didn't help to change the file
Everybody who talks to OVOS has a **session**, and the session has its own copy of the queue. It was copied when the conversation started. So when I changed the file, my conversation was still carrying the old one around.

It sounds silly, and it's really very clever. It means that two people can have **different** queues in the same house at the same time. The one in the children's room needn't have a language model at the back. The one in the kitchen may have one that listens for *please*.
:::

## Six pieces of advice

I don't have a perfect queue to give you. But if I had to write what this book's about on a postcard:

1. **What costs the most if it's missed goes first.** That's *stop*.
2. **Those who are in the middle of something** come next. But they must be able to let go.
3. **Those who know** come before **those who guess**.
4. **Those who ask others** come after those who've got it at home.
5. **Those who never say no** come last. All of them.
6. And when something goes wrong, **look at who took it** before you touch anything. It's nearly always a sentence that's missing, and hardly ever the queue.

## The last case

This one hasn't got an answer at the bottom of the page.

:::break Your own room
Think of somebody you know well: a grandmother, a friend who can't see, a class, a man who's learning Danish, yourself when you've just woken up.

What do they need to have first? What must *never* go wrong? Is it better for them that it guesses, or that it says *I didn't get that*? Who should be allowed to answer when nobody else will?

Write the queue. Try it with twelve sentences that *they* would say. Then count, and do it again.
:::

There were forty-seven skills in the room when we began, and one question. You thought it was about finding the clever one, perhaps. I did.

But there's no clever one in there. There's a row of quite simple ones, who each know one thing, and somebody's thought hard about **who should be asked before whom**. That's all it is. That's where the cleverness lies: in the order, and in everybody being able to say *no, that one isn't mine*.

It's not a bad way to run a room.

## Look it up

[Building your pipeline, in the manual](https://openvoiceos.github.io/beta-technical-manual/building-your-pipeline/) ·
[All the stages there are](https://openvoiceos.github.io/beta-technical-manual/pipelines-overview/) ·
[Make a stage of your own](https://openvoiceos.github.io/beta-technical-manual/pipeline-plugin-authoring/) ·
[PIPELINE-1, the specification](https://github.com/OpenVoiceOS/architecture/blob/dev/pipeline-1.md) ·
[The other books](https://emkay.ai/ovos-guide/)
