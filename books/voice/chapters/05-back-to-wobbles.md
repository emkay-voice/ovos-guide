# 5. Back to wobbles

Here is a sentence, as a computer has it:

`The kettle is boiling, and there is nobody home.`

And here it is, as you want it:

<audio controls preload="none" src="sounds/kettle.mp3"></audio>

There's nobody in there. Nobody ever said that sentence. The person whose voice it is read some *other* sentences aloud, a long time ago, and never heard about your kettle.

So where does it come from?

## First, forget how it's spelt

The trouble with English is that the letters lie. Look at these:

> though · through · tough · bough · cough

Five words, the same four letters at the end, and five quite different sounds. If a voice went by the letters, nobody would understand it.

So the first thing it does is to throw the spelling away, and write the sentence again, in letters that *don't* lie. This is what it made of the kettle:

```
ðə kˈɛtəl ɪz bˈɔɪlɪŋ, and ðeəɹ ɪz nˈəʊbɒdi hˈəʊm.
```

It looks like a secret code. It's just an alphabet where each sign means one sound, and always the same one. The little mark `ˈ` says *lean on this one*. You could read that aloud, with a bit of practice, without knowing any English at all.

That's more or less what the computer is doing.

:::word phoneme
The smallest bit of sound that makes a difference. *Pat* and *bat* are only one phoneme apart. English has around forty-four of them, and twenty-six letters to write them with. You can see why there's trouble.
:::

## When it guesses wrong

Most words are in a big list. But some words are spelt alike, and said in two ways. Then it has to guess:

> I will read it tomorrow. I read it yesterday.

<audio controls preload="none" src="sounds/read2.mp3"></audio>

Did you hear it? It says *reed* both times. We can look in the code, and see why:

```
aɪ wɪl ɹˈiːd ɪt təmˈɒɹəʊ.
aɪ ɹˈiːd ɪt jˈɛstədˌeɪ.
```

`ɹˈiːd`, twice. To get the second one right, it would have had to notice *yesterday*, two words later, and know what that does to a verb. It didn't.

Is there a way round? Yes. It's an old trick, and a very cheap one. You **lie back**:

> I will read it tomorrow. I **red** it yesterday.

<audio controls preload="none" src="sounds/red.mp3"></audio>

It's spelt wrong, and it's said right. Nobody's going to *see* it. Every radio presenter in the world has notes like that in the margin.

:::try
Say your own name with [Emkay](https://app.emkay.ai): *repeat after me*, and then the name. Is it right?

If it isn't, spell it wrong until it sounds right. How far did you have to go?
:::

## Then, draw the line

Now it knows *which* sounds. It doesn't know how long each of them is, how high, or how loud. That's what makes the difference between a voice and a spelling test.

It learned it by listening. Somebody sat in a room and read thousands of sentences aloud, and the computer was given the sound with the text beside it. *When they come to a comma, they go down a little, and wait. When there's a* k *before an* e*, it sounds like this.* Nobody wrote it down as rules. It has just heard it so many times that it can carry on by itself, with a sentence it has never met.

What comes out is a long, wobbly line, just like the one we began with in chapter 1. This voice draws 22,050 points of it for every second.

And you can turn the knobs. Here's the same sentence, with everything a little slower:

<audio controls preload="none" src="sounds/slow.mp3"></audio>

And in a hurry:

<audio controls preload="none" src="sounds/fast.mp3"></audio>

And here with all the small, uneven bits taken away, so that it's done exactly the same every time:

<audio controls preload="none" src="sounds/flat.mp3"></audio>

Which one would you like to have in the kitchen? The first one? The irregular bits aren't mistakes. They're what makes you believe that there's somebody there.

## Somebody was there

Here are two voices, and the same words:

<audio controls preload="none" src="sounds/kettle.mp3"></audio>

<audio controls preload="none" src="sounds/cori.mp3"></audio>

They're two real people. Both of them read books aloud for [LibriVox](https://librivox.org), where the recordings are free for everybody. The first one is called Linda Johnson. There are about twenty-four hours of her, cut up into thirteen thousand small pieces, and people all over the world have used them to teach computers to talk. You may well have heard her before, without knowing who it was.

It isn't always like that. A voice can also be copied from somebody who was never asked. When you choose one, there's a note that comes with it, and it says who it is, and what you may do. In the next chapter, we'll read some of those notes. One or two of them gave me a surprise.

:::hood
How big is a voice? The two you've heard are about 60 megabytes each. That's a few minutes of video. It doesn't have to go anywhere to talk. It can live in a web page, and that's what it does in Emkay: unless you've chosen another voice, it's made **in your own browser**, just as you hear it, and the sentence hasn't been sent to anybody.
:::

## Look it up

[Ears and a voice, in the big book](https://emkay.ai/ovos-guide/universe/12-ears-and-a-voice.html) ·
[TTS plugins, in the manual](https://openvoiceos.github.io/beta-technical-manual/tts-plugins/) ·
[Piper, which made the sounds here](https://github.com/OHF-Voice/piper1-gpl) ·
[LJ Speech, Linda Johnson's recordings](https://keithito.com/LJ-Speech-Dataset/)

*The voices are Piper's* ljspeech *(from recordings in the public domain) and* cori *(from NVIDIA's Hi-Fi Multi-Speaker English TTS Dataset, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)).*
