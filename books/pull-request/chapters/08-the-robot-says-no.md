# 8. The robot says no

There it is. A red cross. It's beside your name, everybody can see it, and it has been there for three whole minutes.

Take a deep breath. Nobody's angry. **Nobody has even looked at it.** It's a robot, and robots are very easy to make red.

## What are they doing there?

As soon as you send a pull request, a small crowd of robots comes running. Each of them can do just one thing. These came to mine:

| The robot | What it wants to know |
|---|---|
| **label** | does your title begin with `fix:` or `feat:` or something like that? |
| **lint** | is the code tidy? |
| **build_tests** | does everything still work? It tries with four different versions of Python |
| **ovoscope** | it starts a small assistant, says sentences to it, and sees if the right skill answers |
| **license_check** | is there anything in here that we aren't allowed to use? |
| **pip_audit** | does it use something with a known hole in it? |
| **CodeRabbit** | it's an AI, and it reads your change and has opinions |

You haven't asked for them. But think of it like this: they're doing the boring part, so that the person who comes afterwards only has to look at what matters. And they never sigh.

:::word CI
*Continuous integration.* It only means that robots try everything, every time somebody changes something. If somebody says *CI is red*, it means that at least one of them wasn't happy.
:::

A yellow dot 🟡 means that it's still working. It may take a while. Go and make some tea.

## Find the line

The red cross says *that* something's wrong. It doesn't say what. For that you have to go in and look, and it's a bit frightening the first time, because what you find is thousands of lines long.

You don't have to read them. Press **Details** beside the red one, and then:

1. **Go to the bottom.** The end is where it gives up, and that's where it says why.
2. **Search for** `FAILED`, `Error` or `E  `. There's a search box for it.
3. **Read *one* line.** The first one that went wrong. The others are often just because of that one.

Then there are three possibilities, and it's good to know which one you've got.

**It's you.** That's the most common, and the best one, because then you can do something. You mend it, on the same path, and send it again. The robots start all over, all by themselves.

**It's the title.** Then you don't even have to touch the code. Press *Edit* up by the title.

**It isn't you.** That happens too. And it's a rather special feeling to sit with a red cross that you haven't earned.

## The twelve red ones

Here's what mine said, when I sent the one with *minutter*:

```
12 failed, 5816 passed
```

Twelve! And all I'd done was to spell a few words properly! I went cold too.

So I read *one* of them:

```
FAILED …test_a_length_chronologia_does_not_read_yet[1203-es-1 siglo] - [XPASS(strict)]
```

*es*. That's Spanish. I hadn't touched anything Spanish.

And then I looked at the name of it. "A length chronologia does not read **yet**." It's a test that says: *we know very well that this doesn't work. It's somebody else's mistake, and we're waiting.* And `XPASS` means: *it was supposed to fail, and it didn't.*

It wasn't red because something had broken. **It was red because something had got better.** Somewhere else, in quite another garden, somebody had mended it. And the test stood there, all confused, shouting that its mistake had gone.

All twelve were like that.

How could I be *sure* that it wasn't me? I did what you did in chapter 5, only the other way round. I had run everything **without** my change, before I began. Twelve failed. The same twelve.

So I left them alone, and wrote it underneath:

> `pytest test` gives the same 12 failures with and without it. None of them are Danish.

That's all you have to do. You don't have to mend everything that's red. You just have to know which ones are yours.

:::break
You can make one go red on purpose. In your own practice repo from chapter 7, make a file called `.github/workflows/no.yml`, and write this in it:

```
on: pull_request
jobs:
  grumpy:
    runs-on: ubuntu-latest
    steps:
      - run: echo "I don't like Mondays" && exit 1
```

Send yourself a pull request. Go in and find out *why* it's red. Then change the 1 to a 0.

You've just made a robot. A useless one, but still.
:::

## When the robot is wrong

CodeRabbit and its friends are a different kind. They don't measure anything. They read, and then they have an opinion, and it's written so nicely that you think it must be right.

Sometimes it is! It may see things that you've stared yourself blind at. And sometimes it's talking nonsense, very politely.

You may say no to it. Write one line about why, so that the next person can see that you've thought about it. What you mustn't do is just press yes to everything because it's easier. It's your name at the top.

## Look it up

[The twelve red ones](https://github.com/OpenVoiceOS/ovos-date-parser/pull/838/checks) ·
[GitHub: about the checks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/about-status-checks) ·
[What ovoscope does, in the big book](https://emkay.ai/ovos-guide/universe/10-does-it-work.html)
