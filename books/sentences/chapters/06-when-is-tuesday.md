# 6. When is Tuesday?

*Tuesday* isn't a day. It's fifty-two days a year.

To know which one you mean, somebody has to know what day it is **now**. Without that, *Tuesday* means as much as *over there* when you're talking on the telephone.

So the first thing a date parser asks isn't *what did you say?* It is *when did you say it?*

:::word anchor
The moment a sentence is read from. *Tomorrow*, *in ten minutes* and *Tuesday* all hang from it, as a boat hangs from its anchor. Move the anchor, and they all move with it.
:::

## A Friday morning

Let's drop our anchor on a Friday, the 25th of December, at ten in the morning. This is what OVOS makes of it:

<!-- asked: tuesday -->
| Said on a Friday morning | OVOS reads |
|---|---|
| *tuesday* | Tuesday 29 December, 00:00 |
| *tuesday at two* | Tuesday 29 December, 02:00 |
| *tuesday at two in the afternoon* | Tuesday 29 December, 14:00 |
| *next tuesday at two* | Tuesday 29 December, 02:00 |
| *friday at two* | Friday 1 January, 02:00 |
| *tonight at eight* | Friday 25 December, 20:00 |
| *the day after tomorrow* | Sunday 27 December, 00:00 |
| *in half an hour* | Friday 25 December, 10:30 |
<!-- /asked -->

Go through them, one by one, and ask yourself if you'd have done the same.

**Tuesday** became midnight. A whole day doesn't fit into a clock, so it has to begin somewhere.

**Next Tuesday** is the same as **Tuesday**. Is it? For some people, *next Tuesday* on a Friday is the one after four days. For others, it's the one *after* that. Families have missed each other's birthdays over this. There's no right answer, so there is nothing for the machine to be right about.

**Friday at two**, said on a Friday morning, went to next *week*. I would have meant today.

And then there's our own.

## Two in the night

*Tuesday at two* became **02:00**. In the middle of the night.

It isn't because it's English:

<!-- asked: two -->
|  | Said | OVOS reads |
|---|---|---|
| English | *tuesday at two* | Tuesday 29 December, 02:00 |
| Danish | *tirsdag klokken to* | Tuesday 29 December, 02:00 |
| German | *dienstag um zwei* | Tuesday 29 December, 02:00 |
| French | *mardi à deux heures* | Tuesday 29 December, 02:00 |
| Spanish | *el martes a las dos* | Tuesday 29 December, 02:00 |
| Italian | *martedì alle due* | Tuesday 29 December, 02:00 |
<!-- /asked -->

Six languages, and the same mistake. Except that it isn't one. Nobody said *afternoon*. Tuesday begins at midnight, and the first *two* it comes to is that one. It's quite logical!

But you *know* it's in the afternoon. How? Not from the grammar. You know it because you know something about **people**. They sleep at night. They have dentists, and meetings, and cakes, and all of that happens in daylight.

And here comes the difficult part. Suppose I teach the computer: *when somebody says two, they mean the afternoon*. Then along comes a baker, who sets his alarm for two every single night. Or a nurse. Or you, because there's an eclipse of the moon.

What would you have done? Here are three ways out, and assistants have tried them all:

1. **Say it back clearly.** *"Your alarm is set for two a.m."* Then you can shout *no!* (OVOS does this for an alarm. It has saved many a dentist's appointment.)
2. **Ask.** *"In the night, or in the afternoon?"* It's safe, but if it asks *every* time, you'll throw it out of the window.
3. **Look at what it's for.** An alarm at seven is in the morning. A dinner at seven isn't.

The third is the cleverest, and the hardest to make, and the most dangerous. When it's wrong, nobody understands why.

:::break
Now try the clock without a day. Say *half past seven* in [the sentence machine](https://emkay.ai/ovos-guide/sentences/machine.html), at different times of the day.

In the morning, it means this evening. In the evening, it means tomorrow morning. *Now* it's thinking ahead: it takes the next one that comes. So why doesn't it do that when you say Tuesday? What would *the next one* be, on Tuesday, when you're standing in a Friday?
:::

## Where is it two?

There's one more thing hiding in there. When it's two o'clock in Copenhagen, it's one in London, and ten in the evening in Tokyo (in winter; in summer it is nine).

If the assistant stands in your kitchen, *two* is two in your kitchen. But what if you ask it from a train, in another country? What if it's running on a computer that is somewhere else altogether? And twice a year, half the world moves its clocks by an hour, so that there's a night with *two* two o'clocks in it. (Which one did the baker mean?)

A great many of the worst bugs in the world have been about time. Whoever invented it wasn't a programmer.

## The riddle

It's five minutes past midnight, and you haven't been to bed yet. You say: *"Wake me up at seven tomorrow."*

Which day?

## Look it up

[ovos-date-parser](https://github.com/OpenVoiceOS/ovos-date-parser) ·
[Dates and times in the manual](https://openvoiceos.github.io/beta-technical-manual/date-parser/) ·
[The sentence machine](https://emkay.ai/ovos-guide/sentences/machine.html)
