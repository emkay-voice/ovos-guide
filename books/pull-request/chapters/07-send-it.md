# 7. Send it

This is what you've got, if you've been along all the way:

- a **copy** of the garden, that belongs to you *(chapter 4)*
- a **branch**, a path of its own in your copy, with just this one change on it *(4)*
- one word, changed in five files, from *i* to *om* *(5)*
- a line in the diary that says why *(6)*

And nobody in the world knows about it. In five minutes, they will.

## What it's really called

It's called a **pull request**, and it's a dreadful name. You aren't *pulling* anything. You're standing at the gate, saying: *I've got something here. Would you like to pull it in?* They do the pulling.

If you call it *an offer*, you've understood it.

:::word pull request
An offer to change something in somebody else's repo. It shows exactly which lines you'd like to change, and there's room to talk about it. Often it's just called a **PR**. Until they say yes, nothing has happened in their garden at all.
:::

That last bit is worth reading twice. **You can't break anything by sending one.** The worst that can happen is that they say *no, thank you*.

## Which gate?

Here's a trap that nearly everybody walks into once. A repo can have more than one branch, and you have to say which of them your change is for.

In most of OpenVoiceOS' repos, the new things go into the one called **`dev`**. It's a kind of greenhouse. When they've been in there for a while, and nothing has died, they're moved out into `master`. In other repos there's only `main`. Look at the top of the repo's page: the branch that's shown there is nearly always the right one.

If you choose wrong, nothing terrible happens. Somebody will write *could you point this at dev?* and you press a button.

## The title has a job to do

On OVOS' repos, a small robot reads your title. It looks at the first word:

| It begins with | It means | And so |
|---|---|---|
| `fix:` | I've mended something | a small step up in version |
| `feat:` | there's something new | a bigger step |
| `docs:` | only words for people | |

Before the colon, you can put in brackets what it's about. Ours is about Danish:

> **fix(da-DK): say "om" and not "i" about the time left**

It's called *conventional commits*. You don't have to know them all by heart. Look at what the others have written, and do the same.

## The three ways

**🌐 In the browser.** When you change a file on GitHub that isn't yours, it makes the copy and the branch for you, behind your back. Then there's a green button, **Propose changes**, and after that **Create pull request**. Look at the line at the top, with an arrow in it. It should have *their* repo and `dev` on the left, and yours on the right. Fill in the title. Press.

(The browser is happiest with one file at a time. We have five. It can be done, but this is where the others begin to be worth the trouble.)

**💻 In Emkay Code.** Press **F1**, and write *Emkay: Suggest my changes*. It asks for a sentence of your own, and does the rest. If your copy isn't on GitHub yet, *Emkay: Put the skill on GitHub…* does that first, and helps you make an account if you need one.

**⬛ In the terminal.** From inside your copy:

```
git push -u origin danish-om
gh pr create --base dev --title 'fix(da-DK): say "om" and not "i" about the time left'
```

It asks you for the rest. (`gh` is GitHub's own tool. Emkay Terminal can fetch a repo and show you what you've changed, but it can't send. For this you need a terminal on a real computer.)

## What you write underneath

You have most of the text already. It's the letter from chapter 3, only shorter. This is what I wrote, more or less:

> In Danish, "i tre dage" means "for three days". "In three days" is "om tre dage". So when I set an alarm, the skill told me that it would ring for three days.
>
> This changes "i" to "om" in the five da-DK dialogs that say how long there is left. The Norwegian ones already say "om".
>
> I'm a native Danish speaker. The new test fails on all five without the change.

Three things: **what**, **why**, and **how you know it's right**. The last one is the one that makes somebody trust you.

And if there's an issue about it, there's one more line to write. For the other mistake, the one with *minutter*, mine begins like this:

> Fixes #749

When it's taken in, number 749 closes all by itself. It's a small thing, but it feels like magic the first time.

:::hood
There's a button for the shy. Press the little arrow beside **Create pull request**, and choose **Create draft pull request**. Then it's there, and the robots look at it, but everybody can see that you aren't ready yet. When you are, press **Ready for review**. In the terminal it's `gh pr create --draft`. I do it nearly every time.
:::

:::warn
**If a machine has helped you, make sure you understand what it did.** If you send in something you don't understand yourself, then the first person to really read it is the one at the other end, and they haven't asked for that job. A good rule is: *can I answer, if somebody asks me why?* Some projects want to be told when an AI has helped, and say so in their rules. Look for them, and follow them.
:::

## The list, before you press

- Is it **one** thing? If the title has an *and* in it, it may be two.
- Have you looked at the list of changes, line by line? Is there anything there you didn't mean to touch?
- Is it for the right branch?
- Would *you* understand it, if you hadn't been there?

Then press the button.

…

You did it! It has a number now. Your name is on it. Somewhere, a telephone says *ping*.

And then, about ten seconds later, there's a red cross on it, and you go cold all over.

Don't. It's a robot. We'll go and see what it wants in the next chapter.

:::try
You can have a go without bothering anybody at all. Make a repo of your own with a text file in it. Make a branch, change a word, and send a pull request **to yourself**. Read it as if it came from somebody else. Be polite when you answer.

Then press *Merge*. Look in the diary. There you are.
:::

## Look it up

[The real one, with *om*](https://github.com/OpenVoiceOS/ovos-skill-alerts/pull/547) ·
[And the one with *minutter*](https://github.com/OpenVoiceOS/ovos-date-parser/pull/838) ·
[How a change reaches a release, in OVOS' manual](https://openvoiceos.github.io/beta-technical-manual/contributing/) ·
[Conventional commits](https://www.conventionalcommits.org/) ·
[Emkay Code](https://dev.emkay.ai/code/) ·
[GitHub's own tool, gh](https://cli.github.com/)
