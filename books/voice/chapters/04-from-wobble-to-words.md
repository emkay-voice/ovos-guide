# 4. From wobble to words

Listen to this. It's one sentence, and two people say it:

<audio controls preload="none" src="sounds/beach.mp3"></audio>

What did they say?

I'll tell you what I *asked* them to say: **It is not easy to wreck a nice beach.** Both of them.

Then I let a computer write down what it heard. For the second voice, it wrote *wreck a nice beach*. For the first voice, it wrote:

```
It is not easy to recognize speech.
```

Go back and listen again. You can hear it both ways, can't you? Now you know what the problem is. **The words aren't in the sound.** There are only wobbles in the sound. The words are something you put there yourself.

## First, make a picture

Sixty thousand numbers is a silly thing to look at. So the first thing it does is to draw them another way:

![A dark picture with glowing stripes and clouds. The stripes lie low and bend, and the clouds stand high.](../images/spectrum.png "full")

That's *Turn off the light in the kitchen*. Time goes from left to right. The deep sounds are at the bottom, the high ones at the top, and it shines where there's something.

Look at the stripes that bend: those are vowels, where your throat hums. The clouds up high are *f* and *s* and *ch*, where there's no hum, only air. And the dark gaps are where your mouth was shut, just before a *t* or a *k*.

There are people who can *read* those. You could learn it. And that's more or less what the computer has done: it's looked at pictures like this one, with the words underneath, until it had been through **seventy-seven years** of people talking, day and night.

:::word STT
*Speech to text*: the part that gets a sound and gives back a line of writing. The one I've used here is called *Whisper*, and it's the one Emkay uses for English, in a small size that can live in a web page.
:::

## Then, guess

When it isn't sure, it does as you do. It asks: *what would somebody be likely to say?*

And people talk about recognizing speech much more than they talk about wrecking beaches. At least the people *it* has heard. So that's what it wrote.

Most of the time, that's a wonderful trick. It's why it can hear you at all, with the radio on. But it has a price, and here it comes. Two voices again, and both of them say *fifty*:

<audio controls preload="none" src="sounds/fifty.mp3"></audio>

```
Set a timer for 50 minutes.
Set a timer for 15 minutes.
```

It isn't stupid. Fifteen minutes is a much more ordinary time for a timer. But you've got a cake in the oven.

:::try
That's why a good assistant says it back: *OK, fifty minutes*. It isn't chatting. It's giving you a chance to say **no!**

Try to trick [Emkay](https://app.emkay.ai): *set a timer for fifteen minutes*, *fifty minutes*, *fifteen minutes*, a little sloppier each time. Then press *What happened?* and look at what it **heard**. When something goes wrong, always look there first. Very often, the clever part did exactly the right thing with the wrong words.
:::

## More and more noise

Here's a sentence with a bit of noise on it:

<audio controls preload="none" src="sounds/noise10.mp3"></audio>

`turn off the light in the kitchen and set a timer for 15 minutes.`

No trouble at all. Here the noise is as loud as she is:

<audio controls preload="none" src="sounds/noise0.mp3"></audio>

`Turn off the lights and the kitchen, and set the timer for 15 minutes.`

It's nearly right. But it wants to turn off the kitchen.

And now there's ten times as much noise as there is voice. Can you hear that there's anybody there?

<audio controls preload="none" src="sounds/noiseminus10.mp3"></audio>

What would you say if somebody asked you what that was? You'd say *I've no idea*. But it's never learned to say that. It's learned to **write something**. I asked two sizes of it. The small one wrote:

`You`

And the bigger, cleverer one wrote:

`Thank you so much for watching. Thank you so much.`

I laughed out loud. Nobody can say for certain where that comes from. But if you've learned to listen from a great heap of videos, what do people say at the end, when there's only noise and music left?

I gave it five seconds with nothing at all. It wrote `You` again.

So there has to be somebody in front of it, who decides whether anybody spoke. That's the one from chapter 3. It isn't clever, but it's a good doorkeeper.

## In the wrong language

This one is in Danish. A Danish voice asks for the light in the kitchen to be **turned off**, and for a timer on fifteen minutes:

<audio controls preload="none" src="sounds/danish.mp3"></audio>

I told the computer that it was English. It didn't mind. It wrote:

`Turn on the lights in the kitchen and set an hour for 15 minutes.`

It *sounds* like somebody who's quite sure of what they're saying. And it's the opposite.

When it knows that it's Danish, it goes much better. But even then, it isn't as good as in English, because the big one has heard far less of it. When Emkay first tried to hear Danish, it got **62 words out of 100** wrong. Then we found another one, made by people who'd recorded all kinds of Danes, young and old, with every sort of accent. It got **22** wrong.

It wasn't only because it was bigger. One of nearly the same size, which had learned a bit of everything, got 39 wrong. This one had just met some Danes.

:::hood
On an OVOS device, you choose who writes it down under `stt` in `mycroft.conf`: something that lives on the device, a server of your own, or somebody else's. The last one means that the sound of your voice leaves the house. [The house book](https://emkay.ai/ovos-guide/house/03-the-ears.html) is about that.
:::

## Look it up

[How a sound is turned into a picture](https://en.wikipedia.org/wiki/Spectrogram) ·
[Whisper, and how it learned](https://github.com/openai/whisper) ·
[Why Emkay hears Danish with something else](https://github.com/emkay-voice/stt-models/blob/main/docs/danish.md) ·
[STT plugins, in the manual](https://openvoiceos.github.io/beta-technical-manual/stt-plugins/)

*The voices are Piper's:* cori *(NVIDIA's Hi-Fi Multi-Speaker English TTS Dataset, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)),* ljspeech *(public domain) and* talesyntese *(CC0).*
