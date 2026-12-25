# 3. A good question

Here's a letter that somebody gets every day:

> **it doesnt work**
>
> hi i tried it and it doesnt work. pls fix

What would you answer?

You'd like to help. But *what* doesn't work? What did they try? Did it burst into flames, or was it just quiet? So you write back and ask, and wait two days, and get half an answer. And then you ask again.

Most people don't write like that because they're lazy. They do it because **they were there**. They saw it happen. It's so clear to them that they forget to say it.

## An issue

On GitHub, such a letter is called an **issue**. Each repo has a list of them, open to everybody. Don't think of it as a complaint. It's more like a note on the garden gate: *there's a hole in the fence behind the shed.*

You don't need to be able to mend the fence to write it. You don't even need to know what a fence is made of. **Finding out that something's wrong is a job in itself**, and somebody who's good at it is worth their weight in gold.

:::word issue
A note in a repo about something that's wrong, something that's missing, or something somebody is wondering about. It has a number, a title and a conversation. It's *open* until it has been dealt with, and then it's *closed*.
:::

## Three questions

A good issue answers three questions. That's all there is to it.

1. **What did you do?** So precisely that somebody else can do the same.
2. **What happened?** What you *saw* or *heard*, not what you think the reason was.
3. **What did you expect?** It seems silly to write it. It's the one most people forget, and it's often the most important.

Here's ours:

> **da-DK: "i {remaining}" should be "om {remaining}" when an alarm is set**
>
> **What I did:** Said *"sæt en alarm til tirsdag klokken to"* to an assistant that speaks Danish.
>
> **What happened:** It answered *"Din alarm er indstillet til tirsdag …, **i** tre dage."*
>
> **What I expected:** *"…, **om** tre dage."*
>
> In Danish, *i tre dage* means "for three days". "In three days" is *om tre dage*. The line is in `locale/da-DK/dialog/confirm_alert_set.dialog`. I think `confirm_alert_playback`, `confirm_alert_script`, `next_alert_timer` and `in_time` have the same mistake.
>
> The Norwegian files (`nb-NO`) have *om*, so they're right.
>
> I'd be happy to send a correction.

Look at what it does.

- **The title** tells it all. Somebody with four hundred issues to go through knows what it's about without opening it.
- **It explains the Danish.** Whoever reads this may be Portuguese. They *can't* see what's wrong, any more than you could in chapter 1.
- **It says "I think"** about the things that aren't certain.
- **It's short.** You've read it already.

And in the last line there's a small present: *I'd be happy to send a correction.* Now nobody has to wonder who's going to do it. They only have to say yes.

(In the end I never sent this one. It was only five words, and when I had it written down, I'd nearly made the correction as well. Then you can go straight to the gate with it, and say the same there. **If you've got the correction in your hand, one of the two is enough.** If you haven't, or if you aren't sure that they'd want it, then ask first.)

:::break
Write it the *wrong* way, and see how bad you can make it. *"Your Danish is terrible."* That's true! And useless. It has no place, no example, and somebody will be sorry who once sat up half the night doing their best.

Then turn it round. What's the smallest thing you have to add before it can be used?
:::

## How you write it

**🌐 In the browser.** Go to the repo, and press **Issues**, and then **New issue**. Some repos give you a form with questions in it. Be kind, and fill it in. The questions are there because somebody has asked them five hundred times.

**💻 In Code.** You write it in the browser as well. But Code can help you find out *what* to write. When you've stopped the skill with a breakpoint, you know exactly where it went wrong. Copy that in.

**⬛ In the terminal.** If something goes wrong in [Emkay](https://app.emkay.ai), its terminal can write half of the letter for you:

```
emkay debug --xray | issue "It says for three days, and not in three days"
```

It gathers the versions, the last errors and what happened with your last questions, and opens GitHub's own page with it all filled in. **Nothing is sent.** You read it through, take out what's nobody's business, and press *Submit* yourself.

With GitHub's own tool, on your own computer:

```
gh issue create --repo OpenVoiceOS/ovos-skill-alerts
```

:::warn
Read it one last time, as if a stranger had written it. Logs love to gather things: names, addresses, what the family said to the kitchen last night. `emkay debug` takes out what it can recognise. It can't recognise everything.
:::

## And then you wait

Most of the people in the garden have a job, and children, and a dishwasher that has to be emptied. So it may take a day. Or a week.

- If somebody asks you something, answer. That's a good sign. They're looking at it.
- If nothing happens in a couple of weeks, you may write one friendly line. *"Is there anything more you need from me?"* One.
- If they say **no**, it isn't about you. Perhaps they know something you don't. Ask why. It's often the most interesting answer you'll get.

And sometimes it turns out that it isn't a mistake at all. I once wrote an issue about a program that couldn't read *fire og tyve* as 24. It was a good one, with examples and everything. Then I read their code, and saw that they had done it on purpose, and that they had a point. So I went back and wrote that under it, for everybody to see.

It's still there. I've decided that it's nothing to be ashamed of. It's what the diary is for.

:::try
Find a repo you like, and read five of its issues. Which one would you like to answer? Which one makes you sigh?

Then write down the mistake you looked for in chapter 2, with the three questions. You don't have to send it. But leave it until tomorrow, and read it again.
:::

## Look it up

[The issue about *fire og tyve*](https://github.com/TigreGotico/numtag/issues/253) ·
[Emkay Terminal: from the log to an issue](https://github.com/emkay-voice/terminal#from-the-log-to-an-issue) ·
[Chat with the people of OVOS, on Matrix](https://matrix.to/#/#OpenVoiceOS-Support:matrix.org)
