# 22. Finding your way

There are nearly seven hundred repos in the OVOS universe, from more than fifty people and groups. Nobody has all of it in
their head. I certainly don't, and that is why I made two of the tools in this chapter.

There are three questions you'll be asking all the time, and each has its own place to look:

| Question | Look in |
|---|---|
| Is there already something that does this? | Klondike |
| How is it *meant* to work? | the manual and the specifications |
| How does it *really* work, tonight? | Atlas |

## Klondike: is there one already?

[OVOS Klondike Mercantile](https://emkay.ai/klondike/) is a shop window with every OVOS skill and plugin that can be found on
GitHub, whoever made it. Look there before you build. Someone may have done half the work, or
the whole of it, or have given up for a reason you'd like to know.

## Atlas: how does it fit together?

[OVOS Atlas](https://emkay.ai/atlas/) reads the code of all of it, every night, and draws the map. Nobody writes it
by hand, so it can't fall behind.

![The atlas following a sentence across the map](../images/atlas-follow.png)

This is our sentence from chapter 1, followed over the map. [Try it](https://emkay.ai/atlas/#say=how%20many%20jokes%20do%20you%20know), and then with a
sentence of your own, in your own language. It is a simulation, worked out from the skills' own sentences. A real OVOS would never have every
skill installed at once. But it is very good at telling you who your competition is.

What I use it for:

### Before you make something

- **Which message do I send?** Look the message up. You see what it is for, what it carries, who sends it, and who hears it, with
  a link to the very line of code. Copying from someone who does it already is a fine way to learn.
- **Is my sentence taken?** *The ecosystem* lists every sentence that two skills both understand. If yours is
  there, you know that before your users do.

### Before you change something

- **Who will this hurt?** A repo's page shows what is built on it. Change a name in a library, and the page shows you
  everyone who will notice.
- **Will it install?** For each repo you can see if tonight's version fits *stable*, *testing* and *alpha*, and what is holding
  it back if it doesn't.

### To keep it tidy

- **Health** shows where the code and its description don't agree: messages that are sent and never heard, and texts with mistakes in them. It isn't a
  list of shame. Many of the findings are quite all right. But I have never looked at my own without finding something.
- **The new names.** For each repo, whether it has moved to the names from [chapter 4](04-from-mycroft.md).
- **Changes** tells you what happened last night. Put a ☆ on the repos you care about, or follow them in a feed
  reader.
- **A badge** for your README, so others can see how it stands.

Your own repo gets in by itself. If it is in Klondike, it is on the map the morning after. Write a small
[`docs/bus.yaml`](https://emkay.ai/atlas/04-docs-bus-yaml.html), and your messages get their explanations too.

> **In Emkay** there is *This Emkay on the map*, under Emkay Dev. It shows the atlas with only the parts that are inside
> the Emkay you are holding.

## Asking in words

All that data is open, and [ovos-prospector](https://github.com/emkay-voice/ovos-prospector) asks it for you, in a terminal:

```
pip install --pre ovos-prospector
python -m ovos_prospector follow "how many jokes do you know" --channel alpha
python -m ovos_prospector message ovos.utterance.handle
python -m ovos_prospector impact ovos-workshop
```

It is also an MCP server, so if you write code together with an AI assistant, the assistant can look things up in the atlas
instead of guessing. I recommend it. They guess very convincingly.

## When they disagree

The specification says one thing, the manual another, and the code does a third. It happens. Then:

1. **The code** is what your users will meet today.
2. **The specification** is where it is going.
3. **The manual** is where somebody would be glad to hear from you.

And this book? It is the one you read in the bath. When it disagrees with the other three, believe them, and
[tell me](https://github.com/emkay-voice/ovos-guide/issues).

## Look it up

[Klondike](https://emkay.ai/klondike/) · [Atlas](https://emkay.ai/atlas/) · [what the atlas is](https://emkay.ai/atlas/01-what-the-atlas-is.html) ·
[getting your repo in](https://emkay.ai/atlas/03-getting-your-repo-in.html) · [the technical manual](https://openvoiceos.github.io/beta-technical-manual/index/)
