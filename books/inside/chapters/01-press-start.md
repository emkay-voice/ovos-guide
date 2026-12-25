# 1. Press Start

Open [app.emkay.ai](https://app.emkay.ai), and count.

The first time I did it with a stopwatch, it took **twenty-seven seconds**. There was a small face with two eyes that looked round, and under it a line of text that kept changing, too fast to read. Then it said *47 skills ready*, and there was a button.

![Emkay's start screen: a small face, 47 skills ready, and two buttons, Start with defaults and Set up.](../images/ready.png)

That's all most people ever see of it. You press the button, and there's somebody there.

But twenty-seven seconds is a long time for a web page. A newspaper is there in one or two. So what's it doing?

## It says so itself

It's not a secret. It's written on the screen the whole time. I stood beside it and wrote it down:

| Second | It says | What's going on |
|---|---|---|
| 2 | *Starting Python…* | a whole programming language is being put into the page |
| 6 | *Fetching Python packages…* | what others have made, that it can't do without |
| 7 | *Fetching OpenVoiceOS…* | there it is! |
| 10 | *Fetching pre-trained intents…* | what it's already practised |
| 10 | *Unpacking…* | |
| 11 | *Starting OpenVoiceOS…* | |
| 14 | *Reading settings…* | are you somebody it knows? |
| 17 | *Finding skills…* | |
| 20 | *Loading intent engines (8/11)…* | those who'll work out what you mean |
| 21–26 | *Loading skills (0/47) … (45/47)* | the clock, the jokes, the fairy tales, one at a time |
| 26 | *Starting speech and screen…* | |
| 27 | *47 skills ready* | |

Do you see what that is? It isn't a page that's being loaded. **It's a computer that's starting.** It's just what your own does when you turn it on in the morning, only faster, and in a tab between your mail and the weather.

:::word boot
To start a computer from nothing. It comes from *pulling yourself up by your own bootstraps*, which can't be done. And yet it's what happens every time: something very small wakes up something a bit bigger, which wakes up something bigger still.
:::

## Nobody else is there

Now for the odd part. When you've pressed the button, then the one you're talking to **isn't on the internet**.

People don't believe that. They think that there's a big machine somewhere, and that the page is a kind of telephone to it. That's how nearly all the others do it. But everything in that table was *fetched*, and then it was started **with you**. The clock is with you. The jokes are with you. It's your own computer that's working it out.

Here's a way to check. Start Emkay, press the button, and ask it one thing, so that it's had time to fetch its ears and its voice. Then turn off your Wi-Fi. Really turn it off. And ask what time it is.

It answers. It's got no reason not to. There wasn't anybody at the other end.

(Leave the tab open, though. If you close it, you can't open it again until you're back on the net: the door itself is still out there, even though everything behind it is at home with you.)

## The second time

I pressed *reload*, and counted once more. **Twenty-five seconds.**

I was a bit disappointed. I'd expected five. Everything had been fetched already! The first time round, the fetching had been about four seconds of it. The rest is just as much work every time: waking up Python, reading the settings, and getting forty-seven skills out of bed.

You know that from home. It isn't finding the shoes that takes time in the morning.

On an old phone it takes longer, and with a slow connection the first time takes *much* longer. But the first time is only once.

:::try
Get a watch, and start Emkay. Can you read all the lines?

If they go too fast, there's a trick. [The terminal](https://emkay.ai/manual/16-terminal.html) (chapter 9) remembers how it went, down to the thousandth of a second. The command's the same one that you'd use on a real Linux machine:

```
dmesg
```

If you'd like to have the terminal beside you while you read, then take [the book's own Emkay](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/inside/profile/whats-inside.json). It asks you first; chapter 10 is about why. It's got nothing to do with your own.
:::

## What this book does

We're going to take the lid off, and we're going to do it slowly, one layer at a time. You don't need to know how to program. You just need to be the kind of person who's wondered what's inside.

Every time we take something out, we'll ask the same three questions. **What is it? Whose is it? And could you use it somewhere else?**

We begin with the biggest of them, which I've just run straight past: *a whole programming language is being put into the page.* How can you do that?

## Look it up

[Emkay in a browser, in the manual](https://emkay.ai/manual/03-emkay-in-a-browser.html) ·
[OVOS in a browser, in the big book](https://emkay.ai/ovos-guide/universe/20-ovos-in-a-browser.html) ·
[What Leaves the House?](https://emkay.ai/ovos-guide/house/)
