# 5. A house from a stick

This is the way without a terminal. You fetch a file, write it to a card or a stick, and turn the machine on. It takes half an hour, and most of that is waiting.

## Fetch and write

1. Go to [emkay-home-bootable's releases](https://github.com/emkay-voice/emkay-home-bootable/releases). Take the file with **raspberry-pi** in its name, or the one with **pc**. Don't unpack it.
2. Open [Raspberry Pi Imager](https://www.raspberrypi.com/software/). It can write both of them, the PC's too.
3. Choose your Pi. For a PC, take **No filtering**, at the bottom.
4. Under the operating systems, go right down to **Use custom**, and take the file.
5. Choose the card or the stick. **Look twice.** Everything on it gets erased.
6. Write.

Everything's in that file: the system, OpenVoiceOS, the skills and Emkay itself. So the house can start even if your internet's down.

## A Raspberry Pi

Put the card in, then the network cable, then the power. That's it.

## A PC

Put in the cable and the stick, and turn it on. Then a PC does something annoying: it starts Windows, as it's always done.

You have to tell it to start from the stick instead. Turn it off and on, and press **F12** again and again until there's a list. On some it's F11, F9 or Esc. Choose the stick.

Then the house asks you something important:

![The house asks: Where should the house live? On the USB stick, or on the PC's disk. Beside it: Are you at the PC? Type the four digits you see on the PC's screen.](../images/where.png "full")

- **On the stick.** Nothing on the PC is touched. That's good for trying it.
- **On the PC's disk.** It's faster and lasts longer. But **everything on the disk is erased**. Windows, the pictures, everything.

So it asks if you're really standing there. There are four digits on the PC's own screen, and you have to type them. If there isn't a screen, give the power button a short press. In that way, nobody can empty your PC from the sofa next door.

## Is anybody home?

Take your phone and open this:

```read
http://emkay-home.local
```

![The house's first page: The house is waking up.](../images/waking.png)

It moves on by itself when it's ready.

:::break Nothing there?
- **Give it five minutes.** The first time is the slowest.
- **Try from a computer.** Some phones don't understand names that end in `.local`.
- **Put a screen on the machine.** It shows its address, and a code to scan.
- **No cable?** After a minute, it makes a small Wi-Fi of its own, **Emkay Home setup**. Join it with your phone, and tell it about your own Wi-Fi.
:::

:::warn Be honest with it
When this was written, the images had been started and tested by machines, over and over again, but hardly by people with a screwdriver in their hand. If you're one of the first, [tell us how it went](https://github.com/emkay-voice/emkay-home-bootable/issues). Also if it just worked.
:::

:::hood Isn't it the same as for the Mark II?
Nearly. There are *two* sorts of image, and they look alike:

- **emkay-bootable** is *one Emkay*. It's got a face, ears and a voice. It's for a Mark II or a Pi with a screen on the shelf.
- **emkay-home-bootable** is *the house*. It's got no face at all.

If you take the wrong one, nothing happens except that you get to write the stick again. The first one has [a book of its own](https://emkay.ai/ovos-guide/mark2/).
:::

## Look it up

[A house from a stick, with pictures](https://emkay.ai/manual/19-a-house-from-a-stick.html) ·
[For a Raspberry Pi](https://emkay.ai/home/pi/) ·
[For a PC or a virtual machine](https://emkay.ai/home/pc/)
