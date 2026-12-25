# 3. What is OVOS, and what is Emkay?

I'm going to spoil it for you: most of Emkay isn't Emkay.

It's easy to think so. You open a web page, there's a face, it answers, and it says *Emkay* at the top. But the part that understood you was there already, long before there was an Emkay. So was the part that found out who should answer.

So let's do it properly. We'll take everything that's in there, put it on the table, and sort it into piles.

## Two piles

I'd worked out how this chapter would go before I began. There would be **two** piles, with a colour each. One for OpenVoiceOS, which runs on all sorts of devices. And one for what only exists in Emkay. The whole book was going to be painted in those two colours.

So I asked a running Emkay what it was made of. It knows. Every package it has inside carries a slip that says who made it, and you can count the lines.

This is what came out:

| Pile | Packages | Lines of Python |
|---|---|---|
| made by OpenVoiceOS and friends | 60 | 236,000 |
| made under the name *emkay-voice* | 66 | 70,600 |
| made by all sorts of other people | 102 | 895,000 |

That's three, and I'd planned for two. It's a good beginning when you've got to change the plan at the first table.

## The pile I'd forgotten

Look at the bottom one. **Three quarters of all the Python in there** has nothing to do with voice assistants at all.

There's one who's good at time zones. There's one who can read calendars, and one who can do sums with long rows of numbers. They were made by people all over the world, who've most likely never heard of Emkay. They made something, and then they put it out on the pavement with a sign: *take it, it's free*.

I'd forgotten them. You always do. They're like the water pipes: you only think about them when something drips.

:::word package
Something somebody has made, wrapped up so that others can use it. It has a name, a number for which edition it is, and a list of the other packages it can't do without. And they've got lists too. That's how you ask for one thing, and a hundred and two move in.
:::

## The pile that wasn't mine alone

Then I looked at the one in the middle. Sixty-six packages, made by us. *There* was the real Emkay, I thought.

It wasn't.

Take the one that plays Ludo. We made it. But there isn't a word in it about browsers. You can put it on a Raspberry Pi with an ordinary OpenVoiceOS, and it'll roll the dice there. It's the same with the fairy tales, the calculator, the lists and the teachers. Even the terminal, which I'd have sworn belonged to Emkay, runs on a real machine as well. **They're made for OVOS.** They only happen to have been made by somebody who also makes Emkay.

So that pile had to be split in two. On one side, everything that can run on any OVOS. On the other side, only what would make no sense outside a browser.

What was left?

| Only in Emkay | Lines |
|---|---|
| the Python that gets it all going, `emkay_mobile` | 12,500 |
| the page itself: buttons, microphone, menus (JavaScript) | 13,900 |
| six small plugins that let OVOS use the browser's sound, sensors and voices | 2,000 |

**About 28,000 lines.** That's *Emkay*. Everything else, you could have somewhere else.

It's around two in every hundred lines. I sat there for a moment and felt rather small. And then I thought that it was the best thing I'd found out in a long time.

## Why it's good news

Imagine it had been the other way round, and we'd made it all ourselves. Then you'd have learned *Emkay*. You'd have made skills for *Emkay*. And the day I got tired of it, or fell off my bicycle, it'd all have been over.

As it is:

- What you learn here, you can use in a box on the shelf, in a Mycroft from the old days, and in things that haven't been made yet.
- If you make a skill for Emkay, you've made a skill for **all** of them.
- And when somebody in Portugal makes OVOS better, Emkay gets better while I'm asleep.

There's a catch, and you should have that as well. When somebody in Portugal *breaks* something, Emkay breaks while I'm asleep.

## So why isn't it two in a hundred difficult?

Because they're the lines in between. Twenty-eight thousand lines, and nearly every one of them is about the same thing: **getting something that was made for a computer to believe that it's on one.**

OVOS says: *start a program for me.* In a browser, nobody can start a program. OVOS says: *put this file on the disk.* There's no disk. OVOS says: *play this through the speaker.* Which speaker?

Somebody has to stand there every time and say *yes, yes, of course, here you are*, and then do something quite different behind its back. That's what the next chapter's about.

:::hood
Here's how you can see that for yourself. On an ordinary OVOS there are a handful of programs running side by side, and they talk to each other. Ask Emkay which programs *it's* running, and you get the same names, and something funny on the right:

```
$ ps
   PID         Up  What
     1        58s  ovos  in Emkay's worker
     2        58s  ovos-audio  in Emkay's worker
     3        58s  ovos-listener  in Emkay's worker
     4        58s  ovos-phal  in Emkay's worker
     5        58s  ovos-gui  in Emkay's worker
```

*In Emkay's worker*, all five. There's only one program. It's playing all the parts itself.
:::

## Three colours, then

So the book has got three colours, and not two. From now on, there's a little mark whenever we take something out and look at it:

| | |
|---|---|
| 🟦 | **ordinary OVOS**: you'll find it on every device |
| 🟩 | **ours, but it runs anywhere**: skills and plugins that you can take with you |
| 🟥 | **only Emkay**: here because we're in a browser |

(The pipes don't have a colour. But they've been thanked now.)

:::try
Guess first, and then look. Which colour are these?

- the clock that answers *what time is it*
- the eyes that look at you
- *Hey Emkay*
- the list of which skill gets to answer first
- the ⚙ in the corner

You can see who made a thing in [Emkay Terminal](https://emkay.ai/manual/16-terminal.html), if you've got it turned on: `emkay skills` shows the skills, and what's after the dot tells you who's behind it. Does it end in `.openvoiceos`, or in `.emkay-voice`?

(The eyes are the tricky one. They'll look at you from a Raspberry Pi too.)
:::

:::break Take one out
Which pile could you do without? Take them one at a time, in your head: what happens to Emkay if the blue pile's gone? The green? The red?

One of the answers is *then it's an ordinary OpenVoiceOS*. Which one?
:::

## Look it up

[Everything Emkay is made of, and thank you for it](https://emkay.ai/manual/21-thanks.html) ·
[OpenVoiceOS](https://openvoiceos.org) ·
[How the browser differs from a device](https://emkay.ai/manual/03-emkay-in-a-browser.html) ·
[OVOS Atlas, a map of it all](https://emkay.ai/atlas/)

*Counted on 25 December 2026 in a running Emkay. Lines are a poor way to measure how much work there is in something, but they're the only thing you can count.*
