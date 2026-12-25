# 5. The face, the ears and the voice

Now we'll take out the parts you can see and hear. I'd bet that you'd say all of those are Emkay's. Let's see.

## The eyes 🟩

Two rings and a mouth. They look round, they blink, they yawn if nothing happens for a long time, and at night they go to sleep.

That's called `ovos-gui-web`, and it was made for Emkay. But it's stuck to a rule: it doesn't know that it lives in a browser app. It knows one thing, and that's how OVOS **asks for a screen**. *Show this page. Look happy. She's listening now.*

It means that you can plug it into any OpenVoiceOS at all, and get those same eyes. It's the ones you see on a Raspberry Pi with Emkay on it, and there it's quite a different machine underneath.

And the other way round: the skills don't know that it's *those* eyes. The weather says *show this page*. It'd look different on another device, and the weather couldn't care less.

:::word interface
What two parts have agreed on, so that they needn't know each other. A plug and a socket. You can change the lamp without calling the power station.
:::

## The ears 🟥

Here it gets more interesting.

There are three ears, as you'll know if you've read [the voice book](https://emkay.ai/ovos-guide/voice/). The smallest one just listens for its name. *Hey Emkay* is a tiny file that we trained, and it 🟩 works on any OVOS.

But the big one, which writes down what you say, is a different story. OVOS asks for it like this: *here's some sound, give me some text.* On a device, there's a plugin for it that runs a big model with a lot of machinery that doesn't exist in a browser.

So we made a plugin of our own. Do you know how long it is? **A hundred and twenty-six lines.** It looks completely ordinary from the front. OVOS has no idea that there's anything funny about it. But when it's handed the sound, it turns round and shoves it through the hatch, to the browser's own machinery. That does the work, and the plugin comes back and says *it says "what time is it"*, as if it had thought of it all by itself.

## The voice 🟥

It's the same thing over again. OVOS says: *read this aloud.* There's a plugin, a hundred and twenty-six lines long. (I had to check that. They're the same length by accident.) It goes to the hatch.

The voice itself, the big file with Alan in it, or with a Dane, 🟩 is the same one you'd use on any other device. It's just being played on another instrument.

## The microphone 🟥

And the microphone? OVOS usually listens to it itself, all day long. It can't do that here. The browser owns the microphone, and it won't hand it over until you've said yes in that little box in the corner.

That's why Emkay has to **ask**, and why there has to be a button you press before it can make a sound. It isn't us who are being polite. It's the browser that insists. I think that's a good thing. I'd like the box in my kitchen to have to do the same.

## So what does it look like from the inside?

It's written down, and you can look:

```
$ ovos-config get stt.module
"ovos-stt-plugin-whisper-browser"
$ ovos-config get tts.module
"ovos-tts-plugin-piper-browser"
$ ovos-config get listener.wake_word
"hey_emkay"
```

Three settings. They're **ordinary OVOS settings** 🟦, in the ordinary file. It just happens to say something with `browser` in it. If you change the word, you get other ears. You can do that in the control panel, or in Emkay's own menu, under the small icon at the top.

That's really the answer to how Emkay can be made with so few lines. OVOS was built by people who thought: *some day, somebody will want to put in another ear.* They didn't know who, or why. They just left a socket in the wall.

:::try
Change the ears. In the control panel, find **Voice**. There's one that uses the browser's own hearing, for example. Is it better? Is it faster?

And what does the icon at the top say now about where your voice is **going**? Look closely. It isn't the same any more.
:::

## Look it up

[The screen, in the manual](https://emkay.ai/manual/04-the-screen.html) ·
[ovos-gui-web](https://github.com/emkay-voice/ovos-gui-web) ·
[Plugins, in the big book](https://emkay.ai/ovos-guide/universe/11-plugins.html) ·
[A Voice of Its Own](https://emkay.ai/ovos-guide/voice/)
