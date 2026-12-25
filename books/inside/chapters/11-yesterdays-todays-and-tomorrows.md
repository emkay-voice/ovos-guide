# 11. Yesterday's, today's and tomorrow's

You wake up one morning, and your telephone looks different. It's updated itself during the night. The button's moved. You didn't ask for that, and you can't go back.

Emkay changes as well. Some days, several times. When you open the page, you get the newest one, whether you like it or not.

But there's a back door.

## /boot

Put four letters after the address: [app.emkay.ai/boot](https://app.emkay.ai/boot/)

![The page Choose a version: the newest at the top, an earlier build under it, one to test, and safe mode at the bottom.](../images/boot.png)

There's no Python here. No face. It's a plain old web page with some buttons on it, and it's meant to be. **It has to work when nothing else does.**

There are four kinds of Emkay on it.

## Today's

At the top. It's the one you get if you don't do anything. It says which number it's got (when I took the picture, it was 704), and what's new in it.

If there's a small green tick that says *started here*, it means that it's managed to start on **your** device before. That's worth more than any promise from us.

## Yesterday's

Under that are the ones from before. There are two buttons:

- **Just this once.** You think that something's been spoilt, and you'd like to be sure. Does it work in the old one? Then it's us who broke it. Does it go wrong there too? Then it was like that all along, or it's something at your end.
- **Stay on this version.** For the day when you need it to *work*, and don't want any surprises.

That first one's the best question you can ask when something's gone wrong. Not *why doesn't it work?* but **when did it last work?** You can nearly always find the answer to that one. And when you've got it, there aren't very many places left to look.

:::word build
Everything put together into something that can run, with a number on it. Every time somebody changes a letter in Emkay, a new one's built. They're never changed afterwards. 701 will always be 701.
:::

## Tomorrow's

This is the odd one. There's a heading that says **To test**, and under it are the ones that **don't exist yet**.

Somebody has made a change. It hasn't been let in, it's waiting for somebody to look at it. But it's been built all the same, only off to one side. So you can go in and *try* it, while it's still being discussed.

When I took the picture, there was one of mine there. It was about how a skill with a typing mistake in it should say *which line* it's on, instead of just being gone. By the time you read this, it'll be in the ordinary one, or else it'll have been turned down.

You don't need to know how to program to do that. *"I tried it on my old tablet, and the text goes outside the edge"* is something those of us who made it **can't** find out for ourselves. We haven't got your tablet.

## The one that does nothing

At the bottom is **Safe mode**.

It starts without the skills you've fetched, without your settings, and **it doesn't save anything**. It's an Emkay fresh from the box, for one single time. The next time you start, everything's back.

If it runs in safe mode, but not otherwise, then you know that it's something you've put in. You haven't lost anything, and you've ruled out half the world.

:::try
Start yesterday's, *just this once*. Go to the terminal and write:

```
cat /etc/os-release
```

What's the number? And what does it say when you've closed the tab and started in the normal way?
:::

## It isn't magic

🟥 The page is only Emkay's. But the idea is as old as the hills: **don't throw the old one away until you know that the new one works.** That's why there are two rooms for the system on a good telephone. It's why the Emkay on a real device, in the next chapter, puts the new edition *beside* the old one and goes back by itself if it can't start.

It's a good rule for other things than computers.

:::break Be a detective
Next time something on your computer or your telephone stops working, ask in this order, before you ask anybody for help:

1. When did it last work?
2. What's changed since then?
3. Can I get back to how it was, and try again?

You'll have solved half of them by number two.
:::

## Look it up

[When something goes wrong, in the manual](https://emkay.ai/manual/05-menus.html#when-something-goes-wrong-versions-and-safe-mode) ·
[What people are changing right now](https://github.com/emkay-voice/emkay/pulls) ·
[The robot says no, in the pull request book](https://emkay.ai/ovos-guide/pull-request/08-the-robot-says-no.html)
