# 4. Where should it think?

Now it asks you the big question. It's on the screen, and it won't go on until you've answered.

> **Where should Emkay think?**

It sounds like something for a philosophy lesson. But it's quite practical. Somebody has to work out what you meant and find an answer, and it takes more room than there is in the box.

Think of a theatre. The Mark II is **the one on the stage**: the face, the ears and the voice. But who's the prompter, who sits in the dark and knows all the lines?

## The three answers

| | Who thinks? | What does it take? | On a Mark II? |
|---|---|---|---|
| **Here** | the box itself | 3 GB of memory or more | **no**, it's only got 2 |
| **With the house** | an Emkay Home | a computer in the cupboard that's always on | **yes** |
| **With Home Assistant** | Home Assistant's own assistant, Assist | a Home Assistant that's always on | **yes** |

So on a Mark II you only see the two last ones. It isn't that somebody's forgotten the first. A box doesn't offer what it can't do. On a Raspberry Pi with 4 GB, all three are there.

:::hood Why not a smaller Emkay?
You could throw out skills until the rest fitted into 2 GB. It's been tried on the drawing board. But then you'd ask it for something, and it would say no, and you'd never know if it was you or the box.

It was better to keep the whole head, and put it somewhere with room.
:::

## The house

**Emkay Home** is a whole Emkay for a whole home. It lives on a computer that you own: a Raspberry Pi with at least 4 GB, an old PC, or a corner of the server if you're the kind who's got one. All the boxes and telephones in your home can use it.

Then you've got everything: the timers, the teachers, the games, the music and the jokes.

And it can talk to Home Assistant as well. You don't have to choose *against* anything.

## Home Assistant

**Home Assistant** looks after lamps, heating and blinds in very many homes. It's got an assistant of its own, which is called **Assist**. It's good at the house: *turn off the light in the kitchen*.

If you've got a Home Assistant already, this is the short way. There's nothing new to install anywhere.

## So which one?

Take the first line that fits you:

1. **You've got Home Assistant, and want to talk to your lamps.** Choose Home Assistant. You can be finished in ten minutes.
2. **You want an assistant that can tell stories, set timers, teach the times tables and play Ludo.** Choose the house.
3. **You want both.** Choose the house, and let the house talk to Home Assistant.
4. **You've got neither.** Then begin with an Emkay Home. You can put it on an old PC with [a stick like this one](https://github.com/emkay-voice/emkay-home-bootable).
5. **You can't decide.** Choose Home Assistant if you've got it. You can change your mind in a minute, and you don't need to write the stick again.

It really is that easy to change. It's the same stick, the same Emkay and the same page.

![The page Where Emkay thinks, twice. First on a new device, where nothing has been chosen yet. Then on one that thinks with the house, and is connected.](../images/thinks.png "full")

:::break Where does your voice go?
This is worth knowing before you choose, and it isn't the same for all of them:

- **With the house:** a Mark II sends the sound to your Emkay Home, which writes down what you said. It stays in your home.
- **With Home Assistant, as a display:** the box writes it down itself, and only the *words* are sent to Home Assistant.
- **With Home Assistant, as a speaker:** the *sound* goes to Home Assistant. What happens then, you've decided there. If you've chosen speech recognition in the cloud, it goes to the cloud.

What's a display, and what's a speaker? That's the next chapter.
:::

:::try
Find out what's on, day and night, in your home. The router is. Is there anything else? A small server, a network disk, an old laptop?

That's where a head could live.
:::

## Look it up

[Where Emkay thinks, in the manual](https://emkay.ai/manual/18-on-a-device.html#where-emkay-thinks) ·
[Emkay Home](https://github.com/emkay-voice/emkay-home) ·
[Assist, at Home Assistant](https://www.home-assistant.io/voice_control/) ·
[What Leaves the House?](https://emkay.ai/ovos-guide/house/)
