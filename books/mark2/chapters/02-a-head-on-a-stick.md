# 2. A head on a stick

You need four things:

- the Mark II, and its power supply
- a **USB stick of 32 GB or more**
- a computer, for a quarter of an hour
- the name of your Wi-Fi, and its password

Why 32? Emkay keeps two copies of itself, so that it has something to fall back on when it gets an update. It also needs room for what's yours. With 16 GB it starts, but it can never be updated.

A decent stick is worth the money. This one isn't going to carry holiday photos from one computer to another. It's going to be a computer's disk, day and night.

## Fetch the image

Go to [emkay-bootable's releases](https://github.com/emkay-voice/emkay-bootable/releases). There's a file for each kind of device. For a Mark II, it's the one with **mark2** in its name, and it ends in `.img.xz`. If there isn't a finished version yet, you'll find it under *Development images*.

It's big. Put the kettle on. You don't have to unpack it.

## Write the stick

Use [Raspberry Pi Imager](https://www.raspberrypi.com/software/). Yes, for a Mark II too. There's a Raspberry Pi 4 inside it.

1. **Device:** Raspberry Pi 4.
2. **Operating system:** go right down to the bottom, to **Use custom**, and choose the file you fetched.
3. **Storage:** your new stick.
4. It asks if you'd like to customise the settings. Say yes, and fill in your **Wi-Fi** and your **time zone**. Leave the name of the machine empty, because Emkay finds a name for itself. Leave the user as **emkay**.
5. Write.

:::warn Look twice at step 3
Everything on what you choose gets erased. Imager can't know which one has your photos on it. If you're in doubt, pull out everything else first.
:::

If you forget the Wi-Fi in step 4, it doesn't matter. The next chapter has a way round it, and it's rather nice.

## Put it in

Turn the Mark II off. Put the stick in the **USB port at the back**. Turn it on.

Now you can sit down. We'll look at what happens in the next chapter.

:::hood Two sides and a drawer
The stick is divided up. There's a side A and a side B, and each has room for a whole Emkay. Beside them is a drawer for what's yours: your settings, your Wi-Fi, the skills you've fetched.

Only one of the sides is awake at a time. When a new version comes, it's written to the side that's asleep. Your drawer isn't touched. Chapter 9 shows why it's so clever.
:::

:::word flash
To write an image to a stick or a card. People say *flash it*, even though there's no flash and no bang.
:::

## Look it up

[The releases](https://github.com/emkay-voice/emkay-bootable/releases) ·
[Raspberry Pi Imager](https://www.raspberrypi.com/software/) ·
[Putting it on the device, in the manual](https://emkay.ai/manual/18-on-a-device.html#putting-it-on-the-device)
