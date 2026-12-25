# 4. Your own copy

You can't dig in somebody else's garden. But you can do something that nobody with a real garden can do. You can say *"I'd like one just like that"*, and in five seconds you've got it. Every flower, the paths, and the whole diary, right back to the first day.

In that one, you can dig as you like.

## Three words that get mixed up

This is where most people get lost the first time, because there are three words that all seem to mean *copy*. They don't mean the same. It's about **where** the copy is.

| | What it is | Where it is |
|---|---|---|
| **fork** | your own copy of the whole garden | on GitHub, under your name |
| **clone** | the same garden, fetched home | on your own computer |
| **branch** | a path in it, where you try *one* thing | in both of them |

So with our timer skill, it looks like this:

```
OpenVoiceOS/ovos-skill-alerts          theirs
        │ fork
        ▼
andlo/ovos-skill-alerts                mine, on GitHub
        │ clone
        ▼
~/ovos-skill-alerts                    mine, at home
        └── danish-om                  the path I'm working on
```

The change goes back up the same way: from home, up to my fork, and from there to their gate.

:::word fork
Your own copy of somebody's repo, on GitHub. It's yours, and it remembers where it came from. Making one is no big thing, and it doesn't mean that you've quarrelled with anybody. People have hundreds of them.
:::

## Why a path of its own?

You could just change something, right there where you are. It works. Once.

But next week you find another mistake. And the first one hasn't been let in yet, because somebody's on holiday. If you did it all in the same place, the two are now tangled up, and you can't send one without the other.

So make a **branch** for each thing. It costs nothing. Give it a name that you can recognise in a month: `danish-om`. Not `fix`, not `test2`, and not `new-new-final`.

And here's a good rule: leave the main path alone. In your copy, `dev` should always look like *theirs*. Then you've always got a clean place to begin.

## The three ways

**🌐 In the browser.** You don't have to do anything! Find the file, press the pencil ✏️ in the corner, and GitHub says something like *you need to fork this repository to propose changes*. Say yes. It makes the copy, and the path as well, when you save.

**💻 In Emkay Code.** Open the skill, make your change, press **F1** and choose *Emkay: Put the skill on GitHub…* If it's somebody else's skill, you get a fork of it, with your changes on a branch of their own.

**⬛ In the terminal.** Two lines:

```
gh repo fork OpenVoiceOS/ovos-skill-alerts --clone
cd ovos-skill-alerts
git switch -c danish-om
```

(All right, three.) The first one makes the fork *and* fetches it home. The last one makes the path, and puts you on it. The `-c` is for *create*.

If you're in doubt about where you are, there's one command that always helps, and never does any harm:

```
$ git status
On branch danish-om
nothing to commit, working tree clean
```

I write `git status` more often than anything else. It's like looking up from the map to see which street you're in.

:::hood
When you've cloned your fork with `gh`, it knows two addresses. The one called `origin` is **yours**. The one called `upstream` is **theirs**. You fetch news from `upstream`, and you send your own things to `origin`. You can see them both with `git remote -v`.
:::

:::break
Go completely mad in your copy. Delete half the files. Write your name everywhere. Then:

```
git restore .
```

It's all back! That's what the diary is for. (It only brings back what the diary knows about. If you've made a *new* file, it's still there. And if you'd spent the whole evening on something good without a commit, it's gone now as well. So be careful with that one.)
:::

## Look it up

[GitHub: about forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks) ·
[Emkay Code](https://dev.emkay.ai/code/) ·
[gh repo fork](https://cli.github.com/manual/gh_repo_fork)
