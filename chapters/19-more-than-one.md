# 19. More than one

One assistant in the kitchen is nice. Then somebody asks for one in the living room, and suddenly you
have two that don't know each other.

## Don't open the bus

The first idea everybody gets is this: the bus is a websocket, so let the living room connect to the
kitchen's.

The [manual](https://openvoiceos.github.io/beta-technical-manual/satellites/) even tells you how, for a network you trust. I'd still say don't.
**The bus has no lock.** Whoever can reach it can hear all that is said in your house, speak with
your assistant's voice, and turn off your lights. That is why it listens only to its own
machine. It isn't a mistake that somebody forgot to fix. The bus is the inside of the assistant, and
the inside of a thing isn't where you put the door.

## HiveMind is the door

[HiveMind](https://github.com/JarbasHiveMind/HiveMind-core) is a companion project that does this
properly. One machine has the skills. The others are **satellites**, which have ears, a
mouth, and perhaps a face.

Each satellite has its own key, and everything between them is encrypted. Each one also has its own list of messages it may
send, and in the newest version that list starts out empty. A new satellite may say nothing at all until you have
allowed it to.

How much a satellite does itself is up to you:

| The satellite does | It sends | Good for |
|---|---|---|
| everything but the thinking | text | a phone, a decent small computer |
| the wake word | sound | something very cheap |
| nothing but typing | text | a terminal, a chat window |

## Now the odd details pay off

Remember all the talk about context in [chapter 2](02-the-bus.md)? This is what it was for.

**The answer finds its way home.** The question from the living room is marked with where it came from. The skill
replies, the mark is still there, and HiveMind sends the answer back to the right satellite. The tea skill has
never heard of satellites, and it works with them.

<!-- spec: session-2.md#2.2 -->
**The conversations don't get mixed.** Each satellite has its own session. When the skill asks the living room "what
kind of tea?", an answer from the kitchen isn't taken for it.

<!-- spec: bridge-1.md#3.3 -->
**The place comes along.** A satellite has a `site_id`, which says where it stands. That is how "turn off the
light" in [the home](14-lamps-and-houses.md) knows which light.

And this is where bad habits cost. A skill that makes a fresh message, or keeps the state of
"the" conversation in `self`, works perfectly until the day there are two of them.

## A house that is already put together

Setting this up by hand means keys, passwords, certificates and a terminal. It is worth doing once, to see how it
fits together. It isn't something you can ask your family to do.

[Emkay Home](https://emkay.ai/home/) is my attempt at the other way. One machine in the house runs OVOS
and HiveMind, with a web page in front:

1. Open the page, and choose a language and a password.
2. Press *Add an Emkay*. It shows a QR code.
3. Scan it with a phone, a tablet or whatever is going to stand in the kitchen.

That phone is now a satellite. The face, the ears and the voice stay on it, and the skills are in the house.
Nobody has seen the word HiveMind, and it has done all the work.

It can live on a Raspberry Pi, an old PC, in Home Assistant, or on the computer you already have. There are
[ready-made images](https://github.com/emkay-voice/emkay-home-bootable) for the first two. The small devices from
the last chapter, those with too little memory to think, are what it was made for. It is early, like the rest of Emkay.
<!-- about: emkay-home/README.md#What it is -->
<!-- about: emkay-home/README.md#Get it -->

## Look it up

[HiveMind](https://openvoiceos.github.io/beta-technical-manual/hivemind-agents/) · [satellites](https://openvoiceos.github.io/beta-technical-manual/satellites/) · [what OVOS trusts](https://openvoiceos.github.io/beta-technical-manual/security-model/) ·
[bridges](https://openvoiceos.github.io/beta-technical-manual/bus-bridge/) · [OVOS-BRIDGE-1](https://github.com/OpenVoiceOS/architecture/blob/dev/bridge-1.md)
