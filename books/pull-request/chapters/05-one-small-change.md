# 5. One small change

Now for the easy bit. We have our copy, and we're on our own path. Find the file, take away `i`, and write `om`:

```
$ git diff
-Din {kind} er indstillet til {begin}, i {remaining}.
+Din {kind} er indstillet til {begin}, om {remaining}.
```

That's what a change looks like. The line with a minus is how it was. The one with a plus is how it is now. The same again in the four other files, and it's done.

Except that it isn't. Now you're standing there in a garden with a spade in your hand, and you begin to look around.

## The spade in your hand

*Indstillet til* is a bit stiff, isn't it? *Sat til* would be better. And there's a comma I don't like. And look, the Swedish one has the same mistake as the Danish. And there's an empty line at the end of that file. And while I'm at it…

**Stop.**

Everything you've seen may be quite right. But imagine the one who gets it. If you send five lines, where one word has been changed, and it says why, they've read it before the coffee is cold. It goes in the same evening.

If you send five lines, and nineteen others, and a comma, then they have to think about each one. They agree with most of it. They don't quite agree about *sat til*. So they have to write to you. And now your *om*, which nobody could have anything against, has to wait for a comma.

> **One change, one thing.** Small ones go in. Big ones lie there and wait.

So what do you do with the rest? Write it down. On a piece of paper, if you like. Each of them can have its own path another day.

And the Swedish? I left it alone. I'm nearly sure. But I'm not Swedish, and *nearly sure* is just how the Danish one got there in the first place. So I wrote it underneath instead: *I think it is the same mistake, but I would rather leave that to a Swede.*

## How do you know it's right?

Now try it. Not because you doubt yourself, but because you'll be asked.

How you do it depends on what it is:

- **A sentence it says:** let it say it. With something in the hole!
- **A sentence it hears:** say it. And say three others that *shouldn't* be taken.
- **Code:** run it, and give it something silly.

In Code, press *Emkay: Run the skill in Emkay*, and hear it for yourself.

If you can write a **test**, it's even better. It's a small program that looks for your mistake, and shouts if it ever comes back. Mine puts *tre dage* in the hole in all five sentences, and looks whether they end in *om tre dage*. And then the most important thing: I ran it **without** my change as well.

```
5 failed
```

And with it:

```
5 passed
```

A test that can't fail hasn't told you anything. It's like a smoke alarm that you've never heard.

## The one that grew

For the other mistake, *minuter*, I thought it was even smaller. One letter. A spelling mistake; nobody's going to suffer from it.

But when I was going to try it, I did something a bit odd. I let the program write a date in Danish, and then I gave it straight back to itself, and asked: *which day is this?*

It had written *onsdag, den en og tyvende januar*. Wednesday the 21st of January.

It read: **the 7th**.

It didn't know its own handwriting! It couldn't find a day in *en og tyvende*, so it took the only thing it understood, which was *Wednesday*. I tried with thirty-six different dates. It got six of them right.

And with *enogtyvende*, in one word? Thirty-six.

It wasn't a spelling mistake at all. It only looked like one. And I'd never have found out, if I hadn't tried what I was so sure about.

:::word test
A small program that tries another program, and says whether it does what it should. They're run every time somebody changes something. In OVOS' repos they're in a folder called `test` or `tests`.
:::

:::try
Take a file from a skill you like, in your own language. Find *one* thing you'd like to change.

Now look at the lines around it for two minutes, **without** changing them. Write down what you wanted to do. Was it hard?
:::

## Look it up

[The change with *om*, line by line](https://github.com/OpenVoiceOS/ovos-skill-alerts/pull/547/files) ·
[The one that grew](https://github.com/OpenVoiceOS/ovos-date-parser/pull/838/files) ·
[Does it work? Testing a skill, in the big book](https://emkay.ai/ovos-guide/universe/10-does-it-work.html)
