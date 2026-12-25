# 5. What it remembers

A secret that's been told is gone in a second. A secret that's been **written down** can be found by anybody, for as long as the paper exists.

That goes for gadgets as well. So far we've been looking at what leaves the house. Now we'll turn round and look at what stays in it.

## Some of it, you want

You say: *set a timer for ten minutes*. It has to write that down somewhere, or it'll have forgotten it in ten minutes, and that's the whole point.

You say: *remember that the bicycle key is in the blue jar*. That one is even clearer. You've *asked* it to write it down.

The interesting part is what it writes down **without** being asked.

## The search

I decided to find out. I said five things to Emkay, and put a rare word in some of them, so that I'd be able to recognise them again:

- who was Ada **Lovelace**
- set a timer for ten minutes called **Zanzibar**
- remember that the **bicycle** key is in the blue jar

And then I went through every file it had, looking for the three words.

I found nothing. Not one of them. *Fantastic!* I thought. *It doesn't write anything down at all!*

And then I noticed something. I hadn't found the **bicycle key** either.

But it had just told me that it would remember it. So it *had* to be there. My search was wrong. There were some hidden folders that it had never looked into, and it hadn't said a word about it. (It looks in them now. I complained.)

:::warn
**An empty hand only tells you something if you know that the hand can catch.** Always look for one thing that you *know* is there. If you don't find that one, then you haven't found out that there's nothing. You've found out that you can't search.
:::

## The second search

This time I looked into everything. And now there was something:

| Where | Lovelace | Zanzibar | bicycle |
|---|:-:|:-:|:-:|
| the list of timers | | ✓ | |
| the things it has been told to remember | | | ✓ |
| the list of who it contacted (chapter 2) | | | |
| **the logs** | ✓ | ✓ | ✓ |

The first three are as they should be. The timer is where the timers are. The key is where the memories are. And the list from chapter 2 kept its promise: it says *who* was asked, and nothing about *what*.

But look at the last line. **It's all there.** Everything I'd said, one line after the other.

## The log that everybody forgets

Nearly every program in the world keeps a **log** of what it's doing, for the one who's going to find out what went wrong. OVOS does too. When somebody writes *it doesn't understand me*, the first question is *what did it hear?*, and the log knows.

So there's a good reason. And it's also a diary of what's been said in the kitchen.

What do you do about that? You don't have to throw it out. You just have to ask *how long is it kept?*

- **In Emkay**, it's in the memory while it's running. If you open the terminal, it's written to a file, so that you can read it. But that folder is never saved. Close the page, and it's gone.
- **On an ordinary OVOS** in a box, there are proper files. When one is full, it begins on a new one, and keeps a few of the old ones. *Full* is fifty megabytes. That can take a long time.

Neither is wrong. But if you give the box away, or sell it, or send a log to somebody who's trying to help you, then you should know what's in it.

:::hood
On an OVOS device, the logs are in a folder called `~/.local/state/mycroft`. The files end in `.log`. Open one, and look for something that you said yesterday.

The *sound* is something else. There are two settings called `record_wake_words` and `save_utterances`. They're both `false`, unless somebody has changed them.
:::

## Four questions about a memory

1. **What** does it write down? Sound, words, or only that something happened?
2. **Where** is it? In the gadget, or with somebody else?
3. **How long** is it there?
4. **Can I delete it**, and see that it's gone?

It's the fourth one that most of them stumble over. *"You can delete your history in the app"* is a good beginning. But does it go away with *them* as well, or only from your screen?

:::try
Say something unusual to the gadget you've got. *What does a purple giraffe eat?*

Then go and look for the giraffe. In the app, in the history, on the maker's web page, wherever you can get in. How many places did you find it? Can you get rid of it again, everywhere?

And tomorrow, look again.
:::

## Look it up

[What's in the logs, in OVOS' manual](https://openvoiceos.github.io/beta-technical-manual/) ·
[The network log, and what it never writes](https://github.com/emkay-voice/emkay/blob/main/docs/network-log.md) ·
[Privacy, in OVOS' manual](https://openvoiceos.github.io/beta-technical-manual/privacy-security/)
