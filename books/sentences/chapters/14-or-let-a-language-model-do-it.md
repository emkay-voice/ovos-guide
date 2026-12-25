# 14. Or let a language model do it?

You've been thinking it for a while now, haven't you?

All this trouble. Numbers in fifteen languages, half eights, holes that don't fit. And meanwhile there are answer machines that you can just *talk to*, that understand crooked sentences and jokes, and speak Danish without making a face. Why not let one of them do it?

It's a good question. Let's try.

## The experiment

I took a small language model, one that's small enough to live in a web page, and gave it the same job. I told it that it was Friday, the 25th of December 2026, at ten in the morning, and asked what date and time I meant. I asked it twice, and allowed it to be a bit more adventurous the second time.

| I said | First answer | Second answer | It should have been |
|---|---|---|---|
| *tuesday at two* | 22 December **2025**, 14:00 | **2 February**, 14:00 | 29 December, 14:00 |
| *tomorrow at half past seven* | 26 December, **15:00** | 26 December, **15:00** | 26 December, 07:30 |
| *in half an hour* | **10:15** | **10:10** | 10:30 |
| *treogfyrre* (43, in Danish) | **1234567890** | **1234567890** | 43 |

Oh dear.

But don't laugh too soon. Look at the first line again, at the **clock**. Both times, it says **14:00**. Two in the *afternoon*!

That's what OVOS couldn't do. It took us a whole chapter to explain why it was so hard. The model just did it, because it has read about a million meetings, and hardly any of them were at two in the night. It has no idea which Tuesday it is. But it knows *people*.

Then I tried the small words, from chapter 8. It could choose between three things: set a timer, tell a joke, or do nothing.

| I said | It chose |
|---|---|
| *set a timer for ten minutes and tell me a joke* | set a timer, tell a joke |
| *don't set a timer* | **tell a joke** |
| *the pasta needs ten minutes* | **set a timer, tell a joke, do nothing** |

It had no trouble at all with the *and*, where OVOS lost the joke on the way. The *don't* was beyond it. (It didn't set a timer, I'll give it that.) And for the pasta, it wanted to do everything there was, and also nothing.

:::warn
This was a **small** model, about the size of a film. The big ones do very much better, and by the time you read this, so will the small ones. Try it yourself, and don't take my word for it. But do *try* it. Don't just suppose.
:::

## What each of them is good at

| | A parser | A language model |
|---|---|---|
| *half eight*, in Danish | right every time, or wrong every time | right nearly every time |
| When it's wrong | you can find the line, and mend it | you can ask it to think harder |
| *the day after my birthday* | no chance | fine, if it knows your birthday |
| How long it takes | you don't notice | sometimes you do |
| Where it runs | on anything | the good ones need a big machine, often somebody else's |
| Says *I don't know* | when nothing fits | much too seldom |

Look at the second line. The Danish *minuter* with a missing *t* was wrong for a long time. But the day somebody saw it, it could be mended with **one letter**, and after that it's right for everybody, for ever. There's no letter to change in a language model. You can't take it aside and tell it about Tuesday.

And look at the last one. For a joke, a wrong answer is a funny answer. For your alarm, on the morning you're flying to Rome, it isn't funny at all.

## So which?

Both, probably. Many people are working on just that: let the model listen to the crooked sentence, and find out what you *mean*. Then let the parser do the sums, because it can count. A dreamer and a bookkeeper.

But then somebody has to know what goes wrong in the one, and what goes wrong in the other. Somebody has to have seen that the dreamer thinks there's a Tuesday in February, and that the bookkeeper gets up at two in the night.

That's you, now.

## The sentence, one last time

> Set a timer for Tuesday at two.

You read it on the first page, and understood it before you'd finished. You still do. But I hope you can't quite help seeing the pieces: the wish, and the holes. The Tuesday that hangs from its anchor. The *two* that's lying there in the middle of the night, perfectly logical, waiting for somebody who knows about people.

Seven words. And you do this **all day long**, with thousands of them, while you're looking for your keys.

It's quite something, what you can do.

## Look it up

[What about language models? in the big book](https://emkay.ai/ovos-guide/universe/17-language-models.html) ·
[Is it clever, or is it guessing?](https://emkay.ai/ovos-guide/mini/11-is-it-clever-or-is-it-guessing.html) ·
[Who Gets the Question?](https://emkay.ai/ovos-guide/question/)
