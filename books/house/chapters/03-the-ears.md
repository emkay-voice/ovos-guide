# 3. The ears

*"Now!"*, the doorman shouted. You say: *turn off the light in the kitchen.*

There's a bit of sound now, a few seconds long. It's a recording of **you**. Not just of the words, but of your voice, and whether you've got a cold, and who's talking behind you.

Somebody has to turn it into words. And that somebody has to have the recording.

## Four places

There are only four places it can happen:

| | Where | Who has the recording? |
|---|---|---|
| 1 | **In the gadget itself** | nobody but you |
| 2 | **Somewhere else in your house**, on a bigger computer | nobody but you |
| 3 | **On a server belonging to somebody you've chosen** | they have, for as long as it takes, or longer |
| 4 | **On a server belonging to those who made the gadget** | they have, for as long as they say |

Number four has been the usual one for years. It isn't because they're bad people. Turning sound into words was heavy work, and a small box on a shelf couldn't do it.

But it can now, more and more often. An ordinary telephone can do it. An *old* telephone can, if you give it a bit of time.

## Who hears what I say?

Ask yours. Emkay answers like this:

> **who hears what I say**
>
> *"Only I do. What you say is recognised right here on the device, by ovos-stt-plugin-whisper-browser, and doesn't leave it."*

![Emkay answers the question on its screen. The small icon at the top right shows where it listens.](../images/who-hears.jpg)

It's a good answer, because it has a **name** in it. You can look that name up and see what it is. *"We protect your voice with industry-leading technology"* is not a good answer, however long it is. There's nothing in it to look up.

And it can change! In Emkay you choose for yourself, and the small icon at the top right says which it is:

| The icon says | It means |
|---|---|
| *On this device* | number 1 |
| *Your Emkay Home* | number 2 |
| *Sending to OpenVoiceOS' public servers* | number 3 |
| *The browser's speech service* | number 4: whoever made your *browser* gets the sound |

Did you see the last one? It surprised me as well, the first time. Many browsers have a speech recogniser built in. It's quick and it's good, and a web page can just use it. But the sound may go to the company that made the browser. Neither you nor the web page see much of it.

:::warn
There's an exception, and I'd rather you heard it from me. **The first time** Emkay starts, it has to fetch its ears, and that may take a while. If you talk to it in the meantime, OpenVoiceOS' public servers can help out. They're run by volunteers. If you'd rather not, say *go offline* first, and it'll wait until its own ears have arrived.
:::

## The words are something too

Now the sound has become text. *Turn off the light in the kitchen.* It's much smaller than a recording, and nobody can hear your cold in it.

But a text can tell a lot. *"Remind me about the hospital on Thursday."* So there's a second question to ask, and many forget it: **where do the words go?** Some gadgets turn sound into words at home, and then send the *words* away to find out what you meant.

With Emkay, that part happens on the device as well. The one that understands you is sitting in the same place as the one that hears you. (What it has to go out and *ask* about, once it has understood you, is another matter. That's the next chapter.)

## And the voice that answers

One more. When it says something out loud, somebody has to *make* that voice, and to do that, they must have the text it's going to say.

*"You have one appointment: the dentist, at ten."*

It's easy to miss, because it's the gadget talking and not you. But if the voice is made on a server, then the server has been told about your dentist.

So there are three questions, and not one:

1. Where's the **sound** turned into words?
2. Where's it decided what the words **mean**?
3. Where's the **voice** made?

:::try
Ask your gadget: *who hears what I say?* Write down the answer, word for word.

Now underline everything in it that you could look up or check. How much is left?
:::

## Look it up

[Where Emkay listens, in its manual](https://github.com/emkay-voice/manual/blob/main/docs/05-menus.md) ·
[Speech recognition in OVOS, and where you can put it](https://openvoiceos.github.io/beta-technical-manual/stt-plugins/) ·
[The public servers](https://openvoiceos.github.io/beta-technical-manual/public-server-stack/)
