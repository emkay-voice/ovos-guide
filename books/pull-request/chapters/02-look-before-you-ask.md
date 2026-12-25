# 2. Look before you ask

You've found a mistake. Your fingers are itching. You're the only person in the world who knows!

Probably not.

Before you write anything at all, use five minutes to look whether somebody has been here before you. It isn't only to be polite. It's because the answer may already be there.

## Whose is it?

First you have to find the right garden. That's harder than it sounds. If an assistant says something silly, it may be the skill's fault. Or the skill just reads aloud what somebody else has given it.

In this book there are really **two** mistakes, and I thought it was one. When you set a timer for ninety minutes in Danish, it says:

> Timer for en time tredive **minuter**, starter nu.

*Minuter* is wrong. That's Swedish! In Danish it's *minutter*, with two t's. So I looked in the timer skill, in all the Danish files, for *minuter*. It wasn't there.

Of course it wasn't. The skill has a sentence with a hole in it, and somebody else fills the hole. That somebody is called `ovos-date-parser`, and it lives in quite another garden.

Three ways to find out who owns a thing:

- **Ask the assistant.** In [Emkay](https://app.emkay.ai) you can open the X-ray and see which skill answered. *What just happened?* works too.
- **Search for the words.** Copy a bit of what it said, and search for it on GitHub, or in the [OVOS Atlas](https://emkay.ai/atlas/), which knows where most things in the OVOS code are.
- **Look it up.** [Klondike](https://emkay.ai/klondike/) is a list of the skills there are, with a link to each garden.

## Has somebody said it?

Every repo has a page called **Issues**. At the top of it there's a search box, and there's already something in it: `is:issue is:open`. It means *only issues, and only those that aren't finished*.

**Take away `is:open`.** That's the trick in this chapter. The mistake you've found may have been mended last week, and then it's in the closed ones, with the answer.

And do the same under **Pull requests**. There may be a correction on its way already.

Search for more than one thing. People don't use the same words as you:

- the wrong word itself: `minuter`
- what it should have been: `minutter`
- the language: `danish`, and `da-DK`
- the name of the file, if you know it

In a terminal, it's one line:

```
gh search issues --repo OpenVoiceOS/ovos-date-parser --include-prs danish
```

## What I found

For *om* and *i*, there was nothing at all. Nobody had seen it.

And for *minuter*:

> **#749 Danish duration and ordinal spellings («minuter», «en og tredivte»)**

It had been there for nineteen days. Somebody had seen exactly the same thing as I had. And they'd seen one **more**: the 31st was written in three words, *en og tredivte*, and in Danish it's only one, *enogtredivte*. I hadn't noticed that.

(Do you know who had written it? A robot. The people behind OVOS have set an AI to look for mistakes, and it says at the very top that no human being has checked it. So I did. It was right, both times.)

So I had two mistakes, and they needed quite different things:

| | Is it known? | What I do |
|---|---|---|
| *i* → *om* | no | tell them |
| *minuter* → *minutter* | yes, #749 | don't write another one! Mend it, and point at that one |

If I'd just written my letter straight away, somebody would have had to read it, find the other one, and close mine with a kind *"this is the same as #749"*. It's two minutes of somebody else's evening. It isn't the end of the world. But I'd have missed the bit about the 31st.

:::word duplicate
An issue that says the same as another one. It happens to everybody. If yours is closed as a *duplicate*, nobody is cross with you. Follow the link, and carry on over there.
:::

## If it's there already

- **Can you add something?** Your language, your version, a sentence that shows it more clearly? Then write that.
- **Can't you?** Then press the thumb 👍 under the first message. It says *me too*, and nobody gets a mail about it.
- **Don't write *"me too"*** or *"any news?"*. Everybody who follows it gets a ping, and there's nothing in it for them.
- **Would you like to mend it?** Say so! *"I'd like to have a go at this one."* Then two people don't sit doing the same thing on the same evening.

:::try
Go to [the timer skill's issues](https://github.com/OpenVoiceOS/ovos-skill-alerts/issues), and find out if somebody has written about *your* language. Remember to take away `is:open`.

Then find an old one that's closed, and read how it ended.
:::

## Look it up

[The issue I nearly wrote twice, #749](https://github.com/OpenVoiceOS/ovos-date-parser/issues/749) ·
[OVOS Atlas: where is it in the code?](https://emkay.ai/atlas/) ·
[Klondike: all the skills](https://emkay.ai/klondike/) ·
[GitHub's help about searching](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/filtering-and-searching-issues-and-pull-requests)
