# 7. The control panel isn't ours

Under ⚙, somewhere behind *Emkay Dev*, there's a door to a much bigger room. In there you'll find rows of settings, a list of all the skills, a log that scrolls by, and a map of who answers first.

It's got Emkay's logo in the corner, and Emkay's blue colour. It looks as though it's part of the whole.

It isn't. **It's OpenVoiceOS' own.** 🟦 The very same one that you'd see if you put OVOS on a small computer and opened its page from your phone.

## A disguise made of settings

So where does the logo come from? You can ask:

```
$ ovos-config get webui
{
  "branding": {
    "name": "Emkay",
    "logo": "…/logo.svg",
    "colors_dark": { "accent": "#22a7f0", … }
  },
  "stores": [
    { "name": "Emkay", "url": "https://store.emkay.ai/data/skills.json" }
  ],
  …
}
```

It's written in the settings! There's a place where you can tell the panel what it's called, what it should look like, and which shop it should fetch skills from. Emkay has filled it in.

If you built your own box tomorrow and called it Gertrude, you'd write *Gertrude* there. You wouldn't have to ask us, and you wouldn't have to change a single line in the panel.

## Why not just change it?

It would've been quicker. Just go in, and write *Emkay* where it says *OpenVoiceOS*. It'd take five minutes.

And then somebody in OVOS makes the panel better. Now there are two: theirs, which is new, and ours, which has *Emkay* written in it. Somebody has to carry the new things across by hand. The week after, there's more. In half a year, nobody can be bothered. And then you've got an old panel with a nice logo.

So there's a rule, and it's been written down: **there must be nothing in the panel that's only for Emkay.** If we need something, we have to ask: *could others use this?* If so, it's made for everybody, with a setting. If not, it has to live somewhere else.

That's a nuisance. It's *often* a nuisance. But that's how the shop, the pages that you can pin, and the colours came about. They're all there because Emkay was missing something. Now everybody's got them.

:::word fork
To take a copy of somebody's program and carry on by yourself. It's allowed, and sometimes it's the right thing to do. But from then on there are two, and they grow apart. *Your First Pull Request* is about the other way.
:::

## A web page without a server

There's one more odd thing about it.

A control panel is a small web server. On an ordinary OVOS, the browser calls it over the network, and it answers with a page. But we've just seen, in chapter 4, that nobody in here can open a door and wait for callers.

So how can you see it?

There's a doorkeeper. Browsers have something called a *service worker*: a small program that stands between a page and the internet and can say *I'll take that one*. When the panel's page asks for something, it thinks that it's calling out into the world. The doorkeeper picks up the phone, turns round, and passes the question through the hatch into the back room, where the panel is sitting. The answer goes the same way back. 🟥

Nothing's left the building. And the panel, which was made for a network, has no idea that there wasn't one.

You'll recognise it by now. **Change the ground under it, and leave the thing alone.**

:::try
Go in and have a look. ⚙ → **Emkay Dev** → the control panel.

Find something that you're sure is Emkay's own. And find something you're sure is OVOS'. Now think about how you could check.

(One way: is there a word about *browser* in it?)
:::

:::break Call it something else
Imagine you're going to make a box for somebody you know. Not for everybody: for that one person. What's it called? What colour is it? Which skills are in the shop, and which aren't?

That's what's in `webui`. You could write it down now.
:::

## Look it up

[The control panel, in the manual](https://emkay.ai/manual/06-control-panel.html) ·
[ovos-control-panel](https://github.com/OpenVoiceOS/ovos-control-panel) ·
[Your First Pull Request](https://emkay.ai/ovos-guide/pull-request/)
