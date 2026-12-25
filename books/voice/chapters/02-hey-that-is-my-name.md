# 2. Hey, that is my name

You're at a party. Everybody's talking. You're not listening to any of them. Then somebody at the far end of the room says your name, and you turn round.

Who was listening?

*Something* in you was. It didn't bother you with all the rest. It only knew one word, and when the word came, it gave you a push.

That's exactly how it's done in a gadget too. There's one very small part that never sleeps and that isn't clever at all. It knows one thing: *Was that my name?* It can't tell you what you said. It doesn't know what a kitchen is. If you read the whole Bible aloud to it, all it would have to say is *no. No. No. No.*

:::word wake word
The words that get its attention: *Hey Emkay. Hey Mycroft.* Until they come, nothing that you say is written down or kept. It's heard, and it's gone again.
:::

## How sure are you?

It doesn't quite say *no*, though. Every 80 thousandths of a second, twelve times a second, it says **how sure it is**, from 0 to 1. And then somebody has decided how sure it has to be. In Emkay, that's 0.8.

I took Emkay's own one, and let some computer voices say all sorts of things to it. This is how sure it got, at the most:

| What was said | Linda | Alan | Amy | A man from the north |
|---|---|---|---|---|
| **hey M K** | **0.97** | **0.96** | **0.98** | **0.95** |
| okay | 0.00 | 0.00 | 0.00 | 0.00 |
| hey Mike | 0.00 | 0.00 | 0.00 | 0.00 |
| they make a cake | 0.00 | 0.00 | 0.00 | 0.00 |
| hey monkey | 0.00 | 0.00 | 0.00 | 0.20 |
| hey, am I OK? | 0.00 | 0.00 | 0.00 | **0.76** |

That's not bad. It isn't fooled by the monkey. But look at the man from the north, who's asking whether he's OK. The way he says it, there's *hey … am … kay* in it, and that was very nearly enough.

Then I let two of the voices read aloud to it, from another book, for nineteen minutes. It never got any surer than 0.03.

## Sorry, Cori

There's one I've left out of the table.

<audio controls preload="none" src="sounds/heyemkay.mp3"></audio>

You heard two voices there, and they both said *hey M K*. Is there anything wrong with the first one? I don't think so. She's called Cori, and you'll meet her again in chapter 5.

I let her say it eight times. It was sure enough **once**. The other voice said it eight times too, and got through all eight.

Nobody has anything against Cori. But the little one has learned its name by *hearing* it. It heard it fifty thousand times, from computer voices, with all sorts of noise on top. My guess is that there weren't many among them who say it quite like her.

That's worth thinking about. When a gadget "can't hear" somebody, people often say to them: *speak up. Speak clearly.* But perhaps they speak just fine. Perhaps there was nobody like them in the room when it learned.

:::try
Say *Hey Emkay* to [Emkay](https://app.emkay.ai) in as many ways as you can: sleepy, whispered, cross, sung, with a biscuit in your mouth.

Which one doesn't work? Then get somebody else to try the same ones. Were they the same?
:::

## Two ways to be wrong

You could just say that 0.3 is enough, couldn't you? Then Cori would get through more often.

Yes. But so would the television. There are two ways to be wrong, and they pull in opposite directions:

- It **doesn't wake up**, though you said it.
- It **wakes up**, though nobody did.

The people who made Emkay's have measured it, with clips full of noise and echo that had been made hard on purpose. At 0.3, it woke up for 31 of 100. At 0.8, it was 25 of 100. So it got a little deafer. But at 0.3, it also woke up by mistake about three times in two hours of talking. At 0.8, about once in four hours.

You can't get rid of both by turning the knob. You can only choose which of them you'd rather live with. In a quiet room, you turn it one way. In a room with a television and four people, you turn it the other.

(And if you want both of them to be better, there's only one way. It has to hear more people.)

## Small on purpose

This little one takes up 205 kilobytes. It's smaller than most photographs. The one that's going to write down what you say, in chapter 4, is hundreds of times bigger.

It has to be small, because it's always on. And because it's small, it can live **inside the gadget**. It doesn't have to send anything to anybody to know that nobody's calling.

So when somebody asks: *does it listen to everything I say?* the honest answer is a funny one. Yes. All the time. And it forgets it again just as fast, because it's too stupid to do anything else.

:::hood
In OVOS, the number is called `threshold` or `sensitivity`, depending on which plugin you use, and it lives under `hotwords` in `mycroft.conf`. For the curious: Emkay's little one was trained for free, on a borrowed computer, in a couple of hours, and the recipe is [there for everybody](https://github.com/emkay-voice/hey-emkay-wakeword).
:::

## Look it up

[How Hey Emkay was made, and all the numbers](https://github.com/emkay-voice/hey-emkay-wakeword) ·
[openWakeWord, which it's built on](https://github.com/dscripka/openWakeWord) ·
[Wake words, in the manual](https://openvoiceos.github.io/beta-technical-manual/wake-word-plugins/) ·
[The ears, in the house book](https://emkay.ai/ovos-guide/house/03-the-ears.html)

*The voices in the sound:* cori *(NVIDIA's Hi-Fi Multi-Speaker English TTS Dataset, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) and* ljspeech *(public domain), both from Piper.*
