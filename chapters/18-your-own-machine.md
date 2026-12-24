# 18. On a machine of your own

You have now seen all the parts. Part 4 puts them on something you can touch.

## The easy way

Take a Raspberry Pi or an old laptop with Linux. Go to [start.openvoiceos.org](https://start.openvoiceos.org), say
what you have and what language you speak, and it gives you one command to run. That command
fetches [ovos-installer](https://github.com/OpenVoiceOS/ovos-installer), which asks a few questions and does the rest.

You need a microphone and a speaker. Spend your money on the microphone. No setting in the world fixes a
bad one. If you haven't bought anything yet, read [the evenings before the first word](14-lamps-and-houses.md) first.

> **Would you rather have an Emkay?** [emkay-bootable](https://github.com/emkay-voice/emkay-bootable) is a finished
> image. You write it to a card or a USB stick, start the machine, and choose your Wi-Fi from your phone. There are
> images for a Raspberry Pi 4 or 5 with a screen and a microphone, and for the Mycroft Mark II. Underneath, it is
> the OVOS from this book, with the skills and the voice already in place. It is early, and it says so itself.
>
> **Look at the memory first.** Thinking takes about 3 GB. A device with less, and that includes the Mark II, is the ears, the voice
> and the face, and lets something bigger in the house do the thinking. More about that in
> [the next chapter](19-more-than-one.md).
<!-- about: emkay-bootable/README.md#Where Emkay thinks -->

Other ways in:

| | For |
|---|---|
| [containers](https://openvoiceos.github.io/beta-technical-manual/docker-deployment/) | you already run a small server |
| [RaspOVOS](https://openvoiceos.github.io/beta-technical-manual/install-raspovos/) | a ready-made card for a Raspberry Pi |
| [Emkay Home](https://emkay.ai/home/) | a whole house, where phones and tablets are the ears |
| `pip` | you want to choose every part yourself |

## How new do you want it?

OVOS comes in three **channels**:

- **stable** gets only corrections. For the kitchen, where other people depend on it.
- **testing** gets new things too, a while before stable.
- **alpha** gets everything the moment it is made. For you.

A channel is nothing more than a list of which versions go together, given to `pip`. The packages are the
same. This book is written against alpha, so if something in it doesn't exist on your machine, that is the
first thing to check.

## Where things are

| | |
|---|---|
| your settings | `~/.config/mycroft/mycroft.conf` |
| each skill's settings | `~/.config/mycroft/skills/<skill_id>/settings.json` |
| the logs | `~/.local/state/mycroft/` |

Your settings file should be short. Only write what you want different, and when something is odd, move the
file away and see if it still is.

## When it doesn't work

Follow the sentence. You know its way by heart now.

1. **Did it hear the wake word?** Is there a sound or a light?
2. **What text did it get?** Look in the log, or open `ovos-tui`.
3. **Who took it?** The log for skills says so.
4. **What did the skill say?** Look for `ovos.utterance.speak`.
5. **Did any sound come out?** Now it is ovos-audio, or the speaker is off.

Somewhere on that list it stops, and that is where the fault is. Nine times out of ten people start by
changing something in step 3 when it went wrong in step 2.

[ovos-xray](https://github.com/emkay-voice/ovos-xray) gives you the picture from chapter 1 on your own machine
too. Install it next to ovos-core.

## Look it up

[Start here](https://openvoiceos.github.io/beta-technical-manual/start-here/) · [the installer](https://openvoiceos.github.io/beta-technical-manual/ovos-installer/) · [the channels](https://openvoiceos.github.io/beta-technical-manual/release-channels/) ·
[where files live](https://openvoiceos.github.io/beta-technical-manual/locations-ref/) · [troubleshooting](https://openvoiceos.github.io/beta-technical-manual/troubleshooting/)
