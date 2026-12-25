# 23. Give it away

You have made something. Now let somebody else have it.

## First, say that they may

**Give it a licence.** Do it before anything else in this chapter.

It feels like paperwork, and it's easy to think that code on GitHub is free for everybody. It is the other way round. What you
write is yours from the moment you write it, and nobody else may use it until you say so. On GitHub people can look at it and
fork it, and that is about all. So a skill without a licence is a present with a note saying *do not open*.

The licence is where you say yes, and on what terms. There are hundreds, but you only need to know three kinds:

| | Others may | They must | Choose it when |
|---|---|---|---|
| **MIT**, **BSD** | do nearly anything, also sell it | keep your name and the licence | you want it as short as possible |
| **Apache-2.0** | the same, and they get a promise about patents | the same, and say which files they changed | you want to fit in with OVOS |
| **GPL-3.0** | use, change and sell it | if they pass it on: do it under the GPL too, with the code | it matters to you that it *stays* free |

The first two are called *permissive*. The third is *copyleft*: whoever gives your work to others must give them the same
freedom you gave. Neither is nicer than the other. They answer different questions: *should everybody be able to use it?* and
*should it always be free?*

**My advice: take Apache-2.0**, unless you have a reason not to. OVOS itself uses it for nearly everything,
and so does all of Emkay. Then your skill can be shipped with OVOS, borrowed from, and built into something else, and nobody has
to stop and think. The project calls it being a [*universal donor*](https://openvoiceos.github.io/beta-technical-manual/license/).

GPL-3.0 is a good choice too, and a skill under it runs perfectly well on OVOS. I have one myself. Just know that others can't
move its code into an Apache project afterwards.

Four things to watch:

- **What you built on.** If your plugin contains somebody else's GPL code, yours has to follow. The speech engine
  espeak-ng is the one people run into.
- **What isn't code.** Sounds, pictures, recipes and jokes have owners as well. For your own, use a
  [Creative Commons](https://creativecommons.org/share-your-work/) licence such as CC BY 4.0. For other people's, check
  first, and write down in the README where they came from.
- **"Non-commercial" sounds kind**, but it isn't open source, and it keeps your work out of more places than you'd think.
- **Don't write your own.** Nobody will know what it means, and that includes you.

In practice it takes a minute. On GitHub, choose *Add file → Create new file*, call it `LICENSE`, and it offers you the texts to pick from. Then
say the same in `pyproject.toml`, so PyPI knows it too:

```toml
license = "Apache-2.0"
```

If you are in real doubt, or there is money in it, ask someone who knows the law. I don't.
[choosealicense.com](https://choosealicense.com/) explains the common ones in plain words.

> **In Emkay** there is a [Copyright Teacher](https://github.com/emkay-voice/ovos-skill-copyright-teacher), if you would rather be told. Ask it about copyright, licences, and why free doesn't
> have to mean gratis.

## Make it findable

1. **Put it on GitHub.** Give it a name like the others, `ovos-skill-…`, and the `LICENSE` file from above.
2. **Add topics.** `openvoiceos`, `ovos` and `ovos-skill`. This is the step everyone forgets, me included. Without them
   it can't be found.
3. **Write a README** that begins with *what you can say*. That is what people want to know.
4. **Put it on PyPI.** Then it is a `pip install` away for everyone.

[Klondike](https://emkay.ai/klondike/) goes through GitHub looking for OVOS skills and tells how complete each
one looks. You don't sign up. Do the four things, and it will find you.

## Let people try it first

Reading about a voice skill is like reading about a song. With a **profile** you can give people a link that starts an
Emkay with your skill in it. Put a file in your repo, `.emkay/profile.json`:

```json
{
  "id": "try-my-skill",
  "name": "Try my skill",
  "lang": "en-US",
  "terminal": true,
  "skills": {"add": ["github:you/ovos-skill-tea@main"]},
  "scripts": {"try.sh": "xray \"is the tea ready\"\n"}
}
```

And link to it from the README, as `https://app.emkay.ai/?setup=` followed by the file's raw address on GitHub.

This book does the same. All its experiments are in one such file. For someone reporting a
bug it is worth its weight in gold: *start this link, run this script, and look*.

## Let people look inside it

A skill with the topic `emkay-skill` turns up in [See my skill](https://dev.emkay.ai/gallery/). There, others can try it, open it as blocks or as code, and
make their own version. That is how most people learn this: they change somebody else's joke.

## Let people translate it

Ask for your skill to be put on [OVOS Localize](https://openvoiceos.github.io/beta-technical-manual/ovos-localize-tutorial/). One day it speaks
Portuguese, and you didn't do a thing.

## Help the rest

OVOS is made by the people who turned up. You needn't be a programmer:

- **Say what went wrong**, with the sentence, what you expected, and what you got. The x-ray gives you
  all three.
- **Translate** an evening's worth of sentences.
- **Record your voice** for the languages that have too few.
- **Correct the manual.** You are the best person to do it, on the day you didn't understand something.
- **Read the specifications** that are [being proposed](21-the-written-promises.md). They are easier to change now than later.

You'll find the people, their Matrix chat and the discussions from the project's [front page on GitHub](https://github.com/OpenVoiceOS).

## The end, more or less

At the beginning I said there are only a few ideas in all this. Here they are again:

- Talk in messages, and don't care who is listening.
- Make small promises, and keep them.
- Ask the sure ones first, and the ones with a hunch later.
- Carry the conversation with you, and don't keep it.
- Keep every sentence out of the code.
- Know what leaves the house.

The rest is tea.

## Look it up

[Contributing](https://openvoiceos.github.io/beta-technical-manual/contributing/) · [updating a skill](https://openvoiceos.github.io/beta-technical-manual/updating-skills/) · [ready-made profiles](https://emkay.ai/manual/17-profiles.html)
