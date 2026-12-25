# 1. Somebody's garden

You've made something. A skill that says what's for dinner, or one that only knows about frogs. It works. And one day, while you're playing with somebody *else's* skill, you see a mistake.

It isn't a big one. A word is wrong. You could mend it in ten seconds, if only it were yours.

This book is about those ten seconds. They look like a wall, when you stand on the outside: *repository, fork, branch, commit, pull request.* When you've been over it once, you'll see that it's a garden fence with a gate in it, and that most people on the other side are glad you came.

## What a repo is

Nearly everything in OpenVoiceOS lives on **[GitHub](https://github.com/OpenVoiceOS)**. Each part has its own place there, called a **repository**, or just a *repo*.

Think of it as a garden.

- It has an **owner**, or a few. They decide what's planted, and what isn't.
- It has a **path all the way round**, and everybody may walk on it. You can look at every flower, from every side, without asking.
- It has a **gate**. You can't just walk in and move the roses. But you can stand at the gate with a plant in your hand, and say: *look, I've got this, would you like it?*
- And it has a **diary**. Everything anybody has ever planted, moved or dug up is written in it, with a name and a date, and *why*.

The diary is the best part. You can open it at any day, and see how the garden looked just then. That's why people dare to change things. Nothing is ever really gone.

:::word commit
One line in the diary, with what was changed. *"On Monday the 20th of July, Andreas changed one word in four files, and this is why."* It's also something you *do*: you make your changes, and then you **commit** them.
:::

## The mistake in this book

We need a mistake. I could have made one up, but it's more fun with a real one. This is one I really found, and I'll tell you honestly how.

OpenVoiceOS has a skill for timers and alarms. When you've set one, it answers. In English, it says:

> Your alarm is set for tuesday at two o'clock, **in** three days.

And in Danish:

> Din alarm er indstillet til tirsdag klokken to, **i** tre dage.

If you don't know any Danish, you can't see that there's anything wrong. If you do, it hurts. *I tre dage* means **for** three days, as if the alarm were going to ring from Sunday until Wednesday. It should be ***om*** *tre dage*.

One word. Two letters.

And here's the embarrassing bit. I looked in the diary, to see who had touched that line last:

```
$ git log --oneline -1 -- locale/da-DK/dialog/confirm_alert_set.dialog
15b9fbb fix(da-DK): restore English placeholder names in dialog templates (#134)
```

That was **me**. In July I mended another word in the same line, the one just to the right of it. I had it on my screen. I was so busy looking for one kind of mistake that I walked straight past the other.

So now you know two things that they don't tell you at the beginning:

1. The people who make these things are just people.
2. You'll see things that they can't, *because* you haven't been staring at them.

## The way through

We'll take this one little word all the way. This is the road, and each bit of it has its chapter:

1. **Look** if somebody has found it already. *(2)*
2. **Tell** the owners about it. *(3)*
3. Take **a copy** of the garden, where you can dig as you like. *(4)*
4. **Change** the word, and nothing else. *(5)*
5. **Write down** what you did, and why. *(6)*
6. Go to the gate, and **offer** it. *(7)*
7. Some **robots** look at it. Then some **people** do. *(8, 9)*
8. And then it's in, and every Dane with an OVOS gets it.

You may stop at any time. If you only do the first two, you've already helped.

## Three ways to walk it

There's more than one way to do each of these things, and none of them is the *real* one. So whenever it matters, I'll show you three:

| | | Good when |
|---|---|---|
| 🌐 | **In the browser**, on GitHub itself | it's a word or two, and you don't need to try it |
| 💻 | **In Code**, that is, [Emkay Code](https://dev.emkay.ai/code/) | it's a skill, and you'd like to hear it before you send it |
| ⬛ | **In the terminal**, with `git` and `gh` | you like it there, or there's a lot to do |

Choose one, and skip the others. You can change your mind in the next chapter.

:::warn Which terminal?
When it says ⬛ in this book, it means a terminal **on a real computer**, with `git` and [`gh`](https://cli.github.com/) installed. The one in [Emkay](https://app.emkay.ai) looks the same, but it lives in a browser, and GitHub won't speak git with a browser. It hasn't got `gh`, and its `git` can only fetch and look: `clone`, `status`, `diff`, `pull` and `log`.

It's good at something else. There you can fetch a skill, change it, and **hear** whether it's right, with nothing to install:

```
git clone github.com/OpenVoiceOS/ovos-skill-count
cd ovos-skill-count
nano ovos_skill_count/__init__.py
emkay skills load .
git diff
```

(It fetches one file at a time, so choose a small skill. The one with the timers has nearly five thousand of them, and takes for ever.) Then you do the sending in the browser. (🌐)
:::

:::warn
You can **look** at everything without an account. To *say* or *send* something you need one. It's free. (GitHub has one rule about age: you must be 13.) What you write there can be read by everybody, also in ten years, so choose a name you can live with, and don't put your address in it.
:::

:::try
Go for a walk. Here's [the garden with the timers](https://github.com/OpenVoiceOS/ovos-skill-alerts).

1. Find the folder called `locale`, and in it your own language.
2. Open `dialog`, and read what the skill says. Would *you* have said it like that?
3. Press **History** at the top of a file. There's the diary. Who was there last?

You can't break anything by looking.
:::

## Look it up

[The timer skill](https://github.com/OpenVoiceOS/ovos-skill-alerts) ·
[How to help, by OpenVoiceOS](https://github.com/OpenVoiceOS/.github/blob/main/CONTRIBUTING.md) ·
[Emkay Code](https://dev.emkay.ai/code/) ·
[How the Danish sentence came to be like that](https://emkay.ai/ovos-guide/sentences/10-building-an-answer.html)
