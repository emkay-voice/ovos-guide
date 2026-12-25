# 8. Teach it a name of its own

Do you have to call it what the others call it?

No. It's in your kitchen.

But remember what we found out in chapter 2. The little one that listens for its name learned it by hearing it fifty thousand times. Do you have to say *hey, Pancake* fifty thousand times?

You used to, more or less. (Or you had a computer do it for you, and that took a night.) But there's a cleverer way now, and it's one of my favourite things in all of OVOS.

## Listen for the sounds, not for the name

In chapter 5, we wrote words in an alphabet that doesn't lie. *Hey pancake* looks like this in it:

```
hˈeɪ pˈaŋkeɪk
```

Now think of somebody who knows **all the sounds** and not one single word. It listens the whole day and mumbles: *there was an* `eɪ`*. There was a* `p`*. There was a* `k`*.*

Then you don't have to teach it your name at all. You only have to write it down. It just waits until it's heard *those* sounds, in *that* order. It's never heard of pancakes. It doesn't have to.

I tried. I didn't train anything. I wrote those few letters, and let five voices say it. **It heard all five.** Then I let two of them read aloud for nineteen minutes, and it didn't wake up once by mistake.

## A good name

So can you call it anything? I tried some more, with the same five voices:

| Name | Heard |
|---|---|
| **hey pancake** | 5 of 5 |
| **oi teapot** | 4 of 5 |
| **good morning pancake** | 4 of 5 |
| hello mister fox | 2 of 5 |
| hey Bob | 2 of 5 |
| Bob | **0 of 5** |

Poor Bob.

Can you see why? *Bob* is three little sounds. That's nearly nothing. So much of what we say is a *b* and an *o*, that it daren't believe it. *Pancake* has got corners. There's a *p*, and a *k*, and one more *k*, and you don't say those by accident.

What I can't explain is Mister Fox. He's long, and he has a fine *ks* at the end. I'd have bet on him. That's why you should **try it**, and not just think about it.

These are the rules I'd go by:

- **Two words**, or one long one. At least six sounds.
- **Hard corners**: *p, t, k*. They stand out in a noisy room.
- **Nothing you say anyway.** *Good morning* isn't a name. Neither is *OK*.
- **Not somebody who lives there.** Not the dog, either. The dog has it hard enough.
- Something you **don't mind shouting**, with guests in the room. This one gets forgotten.

:::try
You can try it right now, without installing anything. There's [a page](https://huggingface.co/spaces/TigreGotico/wakephonehubert-space) where you write a name, and say it into the microphone. It shows you which sounds it thinks it heard. The sound isn't sent anywhere, the manual says: it all happens in your browser.

Find three names. Which one does it like best? And does it like it when *somebody else* says it?
:::

## Do it for real

If you've got an OpenVoiceOS on a device, this is all it takes. First, you fetch the one who knows the sounds:

```bash
pip install -U --pre ovos-ww-plugin-wakeforge
```

Then you ask how the name's said, if you haven't got the alphabet in your head:

```bash
espeak-ng -q --ipa -v en-gb "hey pancake"
```

(That's the British way to say it. Write `en-us` for the American one, or your own language.)

And then you write it in `mycroft.conf`, and start it again:

```json
{
  "listener": {"wake_word": "hey_pancake"},
  "hotwords": {
    "hey_pancake": {
      "module": "ovos-ww-plugin-wakeforge-zeroshot",
      "ipa": "hˈeɪ pˈaŋkeɪk",
      "listen": true
    }
  }
}
```

That's the whole thing. It's called Pancake now.

(Does somebody in the house say it in another way? Then `ipa` can be a list, with both of them in it.)

It's quite new, and it isn't as good as one that's been properly trained. The people who made it have tried it on real people too, and it heard about half. So if you've found The Name, the one it's going to have for the next ten years, then it's worth the trouble to train it. You know how that works now. It has to **hear** it, from as many different people as possible.

:::hood
Emkay in the browser can't do this yet. It only knows the names that came with it. But the one who knows the sounds is in there already. Emkay uses it for something else: to hear if you said *please*.
:::

## Look it up

[A name without training, in the manual](https://openvoiceos.github.io/beta-technical-manual/change-wake-word-without-training/) ·
[The plugin that does it](https://github.com/OpenVoiceOS/ovos-ww-plugin-wakeforge) ·
[Names that are ready to use](https://huggingface.co/OpenVoiceOS/wakehubert-wakewords) ·
[Train one from the bottom](https://github.com/TigreGotico/wakeforge)
