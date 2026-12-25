# 8. Eyes that see through walls

Until now, we've taken things out one at a time and looked at them. But a clock with all its wheels lying on the table isn't going anywhere. If you want to know how it works, you have to see it **while it's running**.

So here's a pair of glasses.

![Emkay's x-ray: every step that a sentence went through, one below the other, with a line about what each one does.](../images/xray.png "full")

It's called **x-ray**. Ask Emkay something. Then press the small speech bubble in the corner, *What just happened?*, and choose **X-ray** at the bottom.

## What you see

It's your sentence, and the way it went through the building. All the ones who were asked are there. Some said *not me*. One of them said *me!*, and how sure it was. And under that, there's what it cost in time.

If you'd rather have it in writing, you can get it in the terminal:

```
$ xray "what time is it"
💬 “what time is it”  en-US
    0.04s  🎯 ovos-skill-date-time → what_time_is_it
    0.04s  ▶ TimeSkill.handle_query_time
    0.04s  🗣 “It's twenty-nine minutes to six in the afternoon”
    1.01s  ✓ done
   → taken by ovos-skill-date-time.openvoiceos  · 1.01s
```

Look at the numbers in front. Four hundredths of a second went by before it knew who should answer **and** what the answer was. The rest of the second went on opening its mouth.

That's how it nearly always is. It isn't thinking that takes time. It's talking.

## Whose are the glasses? 🟩

This one's interesting, because it's changed colour.

It started as a part of Emkay. We'd got a face, and we wanted to see what was going on behind it. It was red, all of it.

Then one day we looked at what it really *did*. It listens to the bus, where all the parts send their notes to each other. It writes down who said what, and when. And then it draws it. There isn't anything about browsers in that. **There's a bus in every OVOS.**

So it was taken out, and got a name of its own: `ovos-xray`. Now you can put it on a small box on the shelf and get the same glasses.

It happens quite often that things change from red to green. You make something for yourself. Then you find out that it was only for yourself because you hadn't thought about it. I haven't seen it happen the other way round.

## Show the code

There's a button in the x-ray which I think is the best one in all of Emkay. It's called **Show the code**.

You asked what time it was. You press it. And there it is: the very lines that gave you the answer. Not an example from a book, and not something similar. *Those* lines, in that skill, a moment ago.

And **Follow the code** goes one further. It takes you through them, one line at a time, and shows you what's in the boxes while it happens. *Now the hour is 17. Now it's asked: do you want twelve hours or twenty-four? Now the sentence is put together.*

You don't have to be able to program to enjoy that. It's like seeing somebody play the piano from above.

How can it do that? You've got half of it already. Python can tell you which line it's on, if you ask nicely, and the skills are just text that's lying there. There isn't a secret, so there's nothing to hide.

Try asking for that from the one you bought in the shop.

:::break Who should have had it?
Ask Emkay these three. Put the glasses on after each one, and see who took it:

- *what is seven times eight*
- *what is the capital of Peru*
- *tell me something nice*

(In the book's Emkay, `sh ~/scripts/08-who-took-it.sh` asks them for you.)

Did you guess right? What happened to the last one? Was there one where somebody *nearly* took it, just before?

If you want to know how that competition works, there's a whole book about it: [Who Gets the Question?](https://emkay.ai/ovos-guide/question/)
:::

## Look it up

[X-ray, in the manual](https://emkay.ai/manual/05-menus.html#x-ray-how-emkay-understood-it) ·
[ovos-xray](https://github.com/emkay-voice/ovos-xray) ·
[The case of the wrong answer, in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/07-the-case-of-the-wrong-answer.html)
