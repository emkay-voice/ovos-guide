# 2. Look in the log

*"We take your privacy seriously."*

You've read that sentence a hundred times. It's on the page with the cookies, it's in the box with the doorbell, and it came with the television. Perhaps it's even true. The trouble is that it sounds exactly the same when it isn't.

So in this book we don't collect promises. We look. And the best place to begin is with one simple question:

**What did it send out today?**

## Ask it

I've got an assistant called Emkay running beside me. I've asked it about the time, a joke, seven times eight, and the weather. Then I asked:

> **what did you send out today**
>
> *"Today I contacted 5 services: model downloads 15 times, en.wikisource.org 6 times, package installs 3 times, the weather 2 times and GitHub once."*

Stop there for a moment. Is that a good answer, or a bad one?

It's a *useful* one. There are things in it that I expected, and there's one that I didn't. That's just what you want from a log. If it only ever told you things you knew, you wouldn't need it.

## One at a time

**The weather.** That's fair. Nobody can tell me the weather without asking somebody who has a thermometer outside. I can look at that one question by itself:

![How Emkay understood "what is the weather". Under Left the house it says: 1 thing left this device, weather, api.open-meteo.com, asked by ovos-skill-weather.](../images/left-weather.png "full")

Look at the third column. *One thing left this device.* It says where it went, and **who** asked: the weather skill, and nobody else.

And now the same picture for *what is seven times eight*. In the third column, it says *"Nothing left this device"*. The sum was done here at the table.

**Model downloads.** That's Emkay fetching its own ears and its own voice, the first time it starts. It's a lot of data coming *in*. My voice isn't going *out*.

**Package installs, and GitHub.** I'd installed something, as people do who write books about it. That was me.

**Wikisource, six times.** Hm.

## The one I didn't expect

Wikisource is a library of old books, run by the same people as Wikipedia. I hadn't asked for a book. So who had?

The log knows. This is it, a line for each time somebody goes out of the door. I've left out the bits that don't matter here, and the ones that came twice:

```
en.wikisource.org   ovos-skill-1001-nights
en.wikisource.org   ovos-skill-andersen-tales
en.wikisource.org   ovos-skill-grimm-tales
```

Fairy tales! There are three skills in there that can read them aloud. When Emkay starts, each of them pops over to the library to fetch the list of stories, so that it's ready if somebody should ask.

Is that bad? I don't think so. No one has said anything about *me* to anybody. But the library can see that *somebody* at my address has switched on something that likes fairy tales, at two in the morning on Christmas Day. It's a small thing. It's still a thing.

And I'd never have known about it, if I hadn't asked.

:::word log
A list of what happened, and when, written down while it happens. A good one says **where** something went and **who** sent it. A good one also knows what *not* to write down. Emkay's never says what you asked about, because then the log would be the very thing you were afraid of.
:::

## Three questions for each line

Whatever gadget it is, and whatever kind of log you've got, you can go through it with these three:

1. **Who is it?** Not *what's the address*, but who's at the other end.
2. **Did I ask for that?** If you did, fine. If not: who did, and why?
3. **What could they learn from it?** Often it's only *"somebody here is awake"*. Sometimes it's a good deal more.

You don't have to be angry about every line. You only have to be able to answer.

## Now shut the door

There's an even better way to find out what something needs: take it away.

> **go offline**
>
> *"I'm offline now. I hear and speak right here on the device, and nothing you say leaves it."*

And then I asked the same things once more:

| I said | Online | Offline |
|---|---|---|
| *what time is it* | "It's ten to two in the morning" | "It is seven minutes past two in the morning" |
| *what is the weather* | "It's currently clear sky and -1.8 degrees celsius." | "I can't get weather reports right now." |

The clock couldn't care less. The weather gives up, and says so. In the log, there's a new line, with one more word in it:

```
api.open-meteo.com   ovos-skill-weather   blocked
```

It *tried*, and it was stopped. That's as honest as a log gets.

## But who writes the log?

Now for the awkward question, and you should ask it, also about the things you like. **This log is written by the one it's about.** It's as if the burglar kept the visitors' book.

So it's only half an answer. The other half is to look from the *outside*, where the gadget has no say:

- **If it runs in a web page**, as Emkay does, your browser keeps its own list. Press **F12**, choose **Network**, and load the page again. Everything is there, and also the things that belong to the *page* and not to the assistant.
- **If it's a box on the shelf**, your router may be able to tell you who it talks to. Look for something called *connected devices*, *traffic* or *log*.
- **If you can't look at all**, pull the cable out, and see what still works. We'll do that properly in chapter 6.

When the inside and the outside tell the same story, you're beginning to know something. When they don't, you've found the most interesting thing of the whole evening.

:::try
**With Emkay.** Open [app.emkay.ai](https://app.emkay.ai), and let it start. Ask it something. Then:

1. Say or write: *what did you send out today*.
2. And: *who hears what I say*.
3. *Go offline.* Ask the same thing again.
4. Press **F12**, look under **Network**, and see if you agree with it.

**With the one you've got at home.** Ask it exactly the same: *what did you send out today?* Write down what it says. Whatever it is, it's an answer.
:::

## Look it up

[Privacy you can check, in Emkay's manual](https://github.com/emkay-voice/manual/blob/main/docs/11-privacy.md) ·
[The log, for any OVOS](https://github.com/emkay-voice/ovos-network-log) ·
[The skill that answers, Guardian](https://github.com/emkay-voice/ovos-skill-guardian) ·
[Ears and a voice, in the big book](https://emkay.ai/ovos-guide/universe/12-ears-and-a-voice.html)
