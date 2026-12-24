# 21. The written promises

In the last chapter Emkay swapped the listener for something quite different, and ovos-core never noticed. That
wasn't luck. It was because somebody had promised something, and both sides kept it.

This chapter is about where the promises are written down. You can skip it if you only make skills. But if you
want to know where OVOS is *going*, this is the place to look.

## A voice operating system

The specifications have a name for what OVOS is, and I like it. It is not an assistant. It is a **voice
operating system**.

An assistant is a product that answers questions. An operating system is what other people's programs run on. It decides
whose turn it is, passes messages, keeps the programs from getting in each other's way, and doesn't care
what they do. Compare:

| On your computer | In OVOS |
|---|---|
| programs | skills |
| the scheduler, which decides who gets to run | the pipeline |
| programs talking to each other | the bus |
| drivers | plugins |

Programs outlive computers when the operating system keeps its promises. That is the idea here too: a skill written
today should run on an assistant nobody has made yet.

## What a promise looks like

They are written in plain English, with one peculiar habit. Some words are in capitals:

- **MUST**: if you don't, you aren't doing what the specification says.
- **SHOULD**: do it, unless you have a good reason, and know what it is.
- **MAY**: up to you. But the others have to cope with it if you do.

Here is one, about the end of a sentence's journey in chapter 1. However it goes, there **MUST** be exactly one
`ovos.utterance.handled`.
<!-- spec: pipeline-1.md#9.5 -->

It is only a line. But now anyone who waits for OVOS to finish knows what to wait for, and anyone who writes a new core
knows what they owe the rest.

**When the code and the specification disagree, the code is wrong.** That is an unusual thing for a project to
say about itself. The code came first here, by years. But it is written down which way the arguments go, and there is
also a list of the [places where they don't agree yet](https://github.com/OpenVoiceOS/architecture/blob/dev/appendix/divergences.md).
I trust a project more when it keeps a list like that.

## All of them

<!-- specs -->
| | About | Status |
|---|---|---|
| [OVOS-AUDIO-1](https://github.com/OpenVoiceOS/architecture/blob/dev/audio-out.md) | Audio Output Service | Draft |
| [OVOS-AUDIO-IN-1](https://github.com/OpenVoiceOS/architecture/blob/dev/audio-in.md) | Audio Input Service | Draft |
| [OVOS-BRIDGE-1](https://github.com/OpenVoiceOS/architecture/blob/dev/bridge-1.md) | Bus Bridge and Opaque Relay | Draft |
| [OVOS-COMMON-QUERY-1](https://github.com/OpenVoiceOS/architecture/blob/dev/common-query.md) | Common Query Pipeline Plugin | Draft |
| [OVOS-CONTEXT-1](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-context.md) | Intent Context | Draft |
| [OVOS-CONVERSE-1](https://github.com/OpenVoiceOS/architecture/blob/dev/converse.md) | Active Handlers and Interactive Response | Draft |
| [OVOS-FACE-1](https://github.com/OpenVoiceOS/architecture/pull/303) | Face Subsystem | *proposed* |
| [OVOS-FALLBACK-1](https://github.com/OpenVoiceOS/architecture/blob/dev/fallback.md) | Fallback Pipeline Plugin | Draft |
| [OVOS-GUI-1](https://github.com/OpenVoiceOS/architecture/blob/dev/gui-1.md) | GUI Display Subsystem | Draft |
| [OVOS-HOME-1](https://github.com/OpenVoiceOS/architecture/pull/312) | Smart Home | *proposed* |
| [OVOS-INSTALL-1](https://github.com/OpenVoiceOS/architecture/blob/dev/install-1.md) | Plugin Installation | Draft |
| [OVOS-INTENT-1](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-1.md) | Sentence Template Grammar | Draft |
| [OVOS-INTENT-2](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-2.md) | Locale Resource Formats | Draft |
| [OVOS-INTENT-3](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-3.md) | Intent Definition | Draft |
| [OVOS-INTENT-4](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-4.md) | Intent and Entity Registration Bus Contract | Draft |
| [OVOS-IOT-1](https://github.com/andlo/architecture/pull/1) | IoT Device | *proposed* |
| [OVOS-MSG-1](https://github.com/OpenVoiceOS/architecture/blob/dev/msg-1.md) | Bus Message | Draft |
| [OVOS-OCP-1](https://github.com/OpenVoiceOS/architecture/blob/dev/ocp-1.md) | Common Playback: the Virtual Media Player | Draft |
| [OVOS-PERSONA-1](https://github.com/OpenVoiceOS/architecture/blob/dev/persona.md) | Persona Pipeline Plugin | Draft |
| [OVOS-PIPELINE-1](https://github.com/OpenVoiceOS/architecture/blob/dev/pipeline-1.md) | Utterance Lifecycle and Pipeline | Draft |
| [OVOS-SCHEDULER-1](https://github.com/OpenVoiceOS/architecture/blob/dev/scheduler-1.md) | Scheduled Events | Draft |
| [OVOS-SESSION-1](https://github.com/OpenVoiceOS/architecture/blob/dev/session-1.md) | Session | Draft |
| [OVOS-SESSION-2](https://github.com/OpenVoiceOS/architecture/blob/dev/session-2.md) | Session Lifecycle and State Ownership | Draft |
| [OVOS-STOP-1](https://github.com/OpenVoiceOS/architecture/blob/dev/stop-1.md) | Stop Pipeline Plugin | Draft |
| [OVOS-TOOLS-1](https://github.com/OpenVoiceOS/architecture/blob/dev/tools-1.md) | Agent Tools | Draft |
| [OVOS-TRANSFORM-1](https://github.com/OpenVoiceOS/architecture/blob/dev/transformer.md) | Transformer Plugins | Draft |
<!-- /specs -->

The ones in the repo are called drafts too, but OVOS is already being built after them. Don't read them in order. Pick by what you are making:

- **a skill**: INTENT-1, 2 and 3, and you'll have met most of it in part 2
- **a pipeline plugin**: PIPELINE-1, then the two about sessions
- **a satellite or a gateway**: MSG-1, BRIDGE-1
- **nothing, you're just curious**: MSG-1. It is short, and the rest stands on it

## How a promise is made

Anybody can propose one. You write it, and send it as a pull request to
[the architecture repo](https://github.com/OpenVoiceOS/architecture). Then the others take it apart.

I have tried it twice, and both are still being argued about as I write. The one about the home is the better story.

Emkay had a way of talking to lamps, and it worked. When it was written down, it got the name it had always had:
*the home*. Rooms, devices and scenes, as one thing on the bus.

By *home* I didn't mean a house with a family in it. A homepage isn't in anybody's living room either. I meant the
place where OVOS and its devices belong, whatever that place is: a flat, a workshop, a classroom, a boat.

The answer was a second proposal, and it was better than a list of corrections. It doesn't begin with a place at all. It begins
with the *device*, and the devices can be in a factory, a car or a tent.

So do we disagree? Less than it looks. We both want the same thing to work in the same places. But I had used a word that says "sofa" to
most people, and what I meant by it was only in my head. A specification is read by people who have never met
you, and they only have the words. That is worth finding out while it is still a draft.

By the time you read this it has probably been settled, and one of the two is gone from the table above.

This is what the drafts are for. It costs an evening to change a page. It costs years to change something that
hundreds of programs rely on.

## Proposing something yourself

- **Build it first.** A promise nobody has tried to keep is only a wish.
- **Write what others can see**, and not how you did it inside.
- **Say what it does *not* cover.** It is the most useful part of a specification, and the one people forget.
- **Leave names out of it.** No brands and no products. If it only makes sense with your program next to
  it, it isn't finished.
- **Show it early**, while you can still bear to change it.

## Look it up

[The architecture repo](https://github.com/OpenVoiceOS/architecture) · [its words explained](https://github.com/OpenVoiceOS/architecture/blob/dev/GLOSSARY.md) ·
[the manual's page about them](https://openvoiceos.github.io/beta-technical-manual/architecture-specs/) · [the proposals right now](https://github.com/OpenVoiceOS/architecture/pulls)
