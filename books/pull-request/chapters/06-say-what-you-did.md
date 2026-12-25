# 6. Say what you did

You've changed it. It works. Now it has to go in the diary.

This is a real page from a diary somewhere, and I'm not going to say whose:

```
fix
fix again
asdf
now it works
no it doesnt
final
```

Whoever wrote it knew exactly what they meant. For about an hour.

## Who's going to read it?

You may think you're writing to the people at the gate. You are. But they aren't the most important ones.

One day somebody will be looking at the line you've changed, and wondering: *why on earth does it say that?* They'll open the diary, and there you are. Perhaps you've stopped using a computer. Perhaps it's three years from now. All that's left of you is that one line.

Most often, it's **yourself**. I've several times looked up who wrote something so odd, and it was me. You remember chapter 1.

## The diary knows *what*

So what should you write? Not what you did. That's there already: one line with a minus, and one with a plus. Everybody can see that you've changed `i` to `om`.

What nobody can see is **why**.

| Not so good | Better |
|---|---|
| `Update confirm_alert_set.dialog` | `fix(da-DK): say "om" and not "i" about the time left` |
| `changed i to om` | the same, and underneath: *"i tre dage" means "for three days"* |
| `fix bug` | *which* one? |

The top row is what GitHub suggests, if you don't write anything yourself. That's why the world is full of it.

Three small habits:

- **Write it as an order.** *Say "om"*, and not *I said "om"*. Then it tells you what happens if somebody takes it in.
- **One line at the top**, short enough to be read in a list. If there's more to say, leave an empty line, and then say it.
- **If you need an *and*, it's two.** Two commits, or perhaps two offers. *Fix the Danish and add an icon* are two things that happened to be on the same evening.

(What's that `fix(da-DK):` doing at the front? It's for a robot. You'll meet it in the next chapter.)

## The three ways

**🌐 In the browser.** When you press **Commit changes…**, there's a box with a field for the title and one for the rest. Don't just press on. Take away what's written there, and write your own.

**💻 In Code.** There's an icon on the left that looks like a branch with a knot on it, *Source Control*. Write in the box at the top, and press ✓.

**⬛ In the terminal.** Look first, always:

```
git status
git diff
```

Is there a file there that you didn't mean to touch? A password you were only trying? Now's the time. Then:

```
git add locale/da-DK
git commit -m 'fix(da-DK): say "om" and not "i" about the time left'
```

`git add` is *what's coming along*, and `commit` is *write it down*. There are two steps because you don't always want everything with you.

:::warn
**Never put a password or a key in a commit.** Not even if you take it out again in the next one. It's in the diary now, and *everybody can turn back the pages*. If it happens anyway, and it happens to people who've done this for thirty years, then don't start by tidying up. Start by changing the password.
:::

## If you've written something silly

Have you just written it, and not sent it yet? Then you can have another go:

```
git commit --amend
```

It takes the last one back, and lets you write it again. When you *have* sent it, let it be. Write a new one. It's a diary, not a CV.

:::try
Open the diary of something you like, and read the last twenty lines. Here's [the timer skill's](https://github.com/OpenVoiceOS/ovos-skill-alerts/commits/dev).

Which one can you understand without opening it? Who writes the best ones? Copy them.
:::

## Look it up

[The timer skill's diary](https://github.com/OpenVoiceOS/ovos-skill-alerts/commits/dev) ·
[Conventional commits](https://www.conventionalcommits.org/) ·
[GitHub: when something secret got out](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
