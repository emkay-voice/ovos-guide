# 6. Three other doors

If you've already got a house from chapter 5, go on to the next one. This is for you if the machine's got something on it that you want to keep.

## One line

You've got a machine with Linux: a Raspberry Pi that does other things, an old PC, a server. Open a terminal on it and write this:

```terminal
curl -fsSL https://emkay.ai/home.sh | bash
```

It looks at the machine, fetches what's missing, starts the house, and finishes with an address and a code to scan. While it's working you get one line for each step, in your own language. The rest is in a log, for those who like that sort of thing.

:::break Should you write that?
You've just been asked to fetch a program from the net and run it, without looking. That's a thing you should *always* stop and think about, whoever's asking.

So look at it first. Leave out the last bit, `| bash`, and it's shown to you instead of being run. It's long, but it's written so that people can read it.
:::

Afterwards there's a small command on the machine:

| You write | Then |
|---|---|
| `emkay-home` | you see if it's running, and its address |
| `emkay-home update` | it gets the newest |
| `emkay-home logs` | you see what it's doing |
| `emkay-home restart` | it starts again |
| `emkay-home uninstall` | it moves out, and asks before it throws your things away |

### If you've got a server with Proxmox

You've got two choices. Make a small **container** with Linux in it, and use the one line there. Remember to turn on *nesting*. The installer tells you if you forgot. Or make a **virtual machine** and give it the PC image from chapter 5 as its disk. Then make the disk 32 GB *before* you start it for the first time, because it's divided up then.

The container uses less. The virtual machine updates itself with a way back. Both can have a snapshot taken before you try something silly, and that's worth its weight in gold.

## In Home Assistant

This is for **Home Assistant OS** and **Supervised**. If you've got one of the others, use the one line.

1. **Settings → Apps → ⋮ → Repositories**, and add `https://github.com/emkay-voice/emkay-home`. (It used to be called *Add-ons*.)
2. Install **Emkay Home**, and start it.
3. Open its page. Turn on **Show in sidebar**, and you've got it in the menu.

Two things are different here:

- **The address.** Home Assistant is already sitting in the good places, so the house gets number 8443: `https://homeassistant.local:8443`.
- **Updates and backups** come from Home Assistant, together with all the rest. That's the best argument for this door.

:::warn Two on one small machine
A house and a Home Assistant together on one little Pi is asking a lot of it. If the lights start answering slowly, the house wants a place of its own.
:::

## Double-click

Fetch [emkay-home-portable](https://github.com/emkay-voice/emkay-home-portable/releases), unzip it, and double-click on **Start Emkay Home**. There's one for Windows, one for Mac and one for Linux.

The first time takes a while. And Windows or the Mac will probably say that it doesn't know who made this. That's true enough. It costs money every year to be known.

It's a fine way to spend a rainy Sunday finding out if you want a house. But when you close the lid, the light goes out for everybody.

:::try
Whichever door you took, write the address down on a piece of paper and put it on the machine. *This is the house. Don't pull out the plug.* And the date.

You'll laugh at it now, and be glad of it in a year.
:::

## Look it up

[One line](https://emkay.ai/home/line/) ·
[Home Assistant](https://emkay.ai/home/ha-app/) ·
[Windows, Mac and Linux](https://emkay.ai/home/app/) ·
[The installer, to read](https://github.com/emkay-voice/emkay-home/blob/main/install/home.sh)
