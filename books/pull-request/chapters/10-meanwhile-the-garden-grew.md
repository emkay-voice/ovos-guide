# 10. Meanwhile, the garden grew

You made your copy last Tuesday. It was exactly like theirs.

It isn't any more. While you've been sitting there with your little word, others have been in there. They've planted something, and moved the bench. In the timer skill, there were six new versions in the three days before I sent mine.

Most of the time it doesn't matter. You've changed something over here, they've changed something over there, and git puts it all together without asking anybody. It's very good at that.

But sometimes two people have had their hands on **the same line**.

## A conflict

It sounds like a quarrel. It isn't. It's git being honest: *I've got two versions of this line. I can't tell which one is right. Would you look at it?*

I made one on purpose, so that you can see what it looks like. In my copy, I'd changed *i* to *om*. Meanwhile, somebody else had made the same sentence shorter:

```
CONFLICT (content): Merge conflict in locale/da-DK/dialog/confirm_alert_set.dialog
Automatic merge failed; fix conflicts and then commit the result.
```

And inside the file, it now looks like this:

```
<<<<<<< HEAD
Din {kind} er indstillet til {begin}, om {remaining}.
=======
Din {kind} er sat til {begin}, i {remaining}.
>>>>>>> upstream/dev
```

It looks dreadful. But it's only three lines of string that git has put up around the place:

- Between `<<<<<<<` and `=======` is **yours**.
- Between `=======` and `>>>>>>>` is **theirs**.

Now you have to be the wise one. Which is right? Have a look before you read on.

…

**Neither of them.** I'd mended *om*. They had mended *sat*. If you just choose yours, you've thrown their work away. If you choose theirs, the mistake is back. What it ought to say is something that's in neither of them:

```
Din {kind} er sat til {begin}, om {remaining}.
```

That's why git doesn't do it by itself. It can see that there are two. It can't see what they *mean*.

Take away the three lines of string, save, and you're done.

:::word merge
To put two paths together into one. It's also the word for the great moment when your pull request is taken in: then it has been *merged*.
:::

## The three ways

**🌐 In the browser.** If there's a conflict, it says so at the bottom of your pull request, and there's a button: **Resolve conflicts**. You get the file with the strings in it, and mend it there. If it only says that you're behind, there's one called **Update branch**. Press it.

**💻 In Code.** The two versions are shown in different colours, with small links above them: *Accept Current*, *Accept Incoming*, *Accept Both*. They're fine, but you may also just write the right thing yourself, as we did.

**⬛ In the terminal.** Fetch their news, and put it together with yours:

```
git fetch upstream
git merge upstream/dev
```

If it goes wrong, and you'd rather go home, there's an emergency exit:

```
git merge --abort
```

Then everything's as it was. When you've mended it:

```
git add locale/da-DK
git commit
git push
```

:::warn
You may come across somebody who says that you should *rebase*, and that it's much nicer. It's another way to do the same thing, and it's good when you know it. But it writes in the *old* pages of the diary. Wait until you've got an afternoon to spare, and a copy you don't mind losing.
:::

## And then, one day

The colour on it changes. It was green, and now it's **purple**.

> **Merged**

That's it. You're in.

Read what it says up there, because it's a rather nice sentence. It says that somebody merged *your* commits into *their* garden. Your name is in the diary. It'll be there as long as there's a diary.

And what happens now? In OVOS, it goes like this:

1. Your change is in `dev`. A robot sees the `fix:` in your title, and makes a new version of it straight away. It has an **a** in the number, like `0.14.4a1`. It's for those who like things fresh.
2. When it has been lying there for a while, and nothing's on fire, one of the owners says yes to a real version, without the *a*.
3. And one morning, somebody in Denmark, whom you've never met, sets an alarm. It says ***om*** *tre dage*. They don't notice anything.

That's how you know that it's right.

(And mine? It had just been sent when I wrote this. You can see [how it went](https://github.com/OpenVoiceOS/ovos-skill-alerts/pull/547).)

:::try
Make a conflict yourself. In your practice repo, make two branches, and change **the same line** in both, to two different things. Merge the first one. Then try the other.

It's much better to have seen one on a quiet day than on a busy one.
:::

## Look it up

[GitHub: resolving a conflict](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github) ·
[How it went with *om*](https://github.com/OpenVoiceOS/ovos-skill-alerts/pull/547) ·
[The timer skill's versions](https://github.com/OpenVoiceOS/ovos-skill-alerts/releases)
