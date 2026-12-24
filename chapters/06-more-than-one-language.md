# 6. More than one language

Most voice assistants speak English and then, a few years later, some of the big languages. I am Danish. I
care about this chapter.

## A folder per language

```
locale/
├── en-US/
│   ├── make.intent
│   └── brewing.dialog
└── da-DK/
    ├── make.intent
    └── brewing.dialog
```

The files have the same names in each folder, and the code only ever uses the names. That is how
`speak_dialog("brewing")` comes out in the language you asked in.

It isn't translation in the ordinary sense. Nobody says "put the kettle on" word for word in Danish. We
put the kettle *over*. A good `.intent` file isn't a translation of the English one at
all. It is what people in that language would have said in the first place.

## The notation

| Write | It means |
|---|---|
| `(some\|a cup of)` | one of them |
| `(some\|)` or `[some]` | it, or nothing |
| `{kind}` | anything at all, and tell me what it was |

Put a few together and one line stands for many sentences:

<!-- code: guide:examples/tea/ovos_skill_tea/locale/en-US/make.intent -->
```text
make (some|a cup of|) tea
make (some|a cup of|) {kind} tea
put the kettle on
```

And in Danish:

<!-- code: guide:examples/tea/ovos_skill_tea/locale/da-DK/make.intent -->
```text
lav (noget|en kop|) te
lav (noget|en kop|) {kind} te
sæt kedlen over
```

## Words from the sentence

`{kind}` is a **slot**. What was said in its place comes with the message:

```python
kind = message.data.get("kind")
```

In a dialog the same braces go the other way. `{kind} tea in {minutes} minutes.` is filled in by the
code:

```python
self.speak_dialog("brewing", {"kind": kind, "minutes": minutes})
```

A dialog file can have several lines, and OVOS picks one at random. Two or three are enough to stop
it sounding like a machine. This costs nothing, and it is the cheapest improvement you can make to
a skill.

## The trap I walked into

When I wrote this skill, "make some green tea" worked at once. Then I said "make some tea", and it
answered:

> some tea in 4 minutes.

Look at the second line of the intent again. `(some|a cup of|)` may be *nothing*, and then the line
is `make {kind} tea`. So "make some tea" fits it perfectly, with *some* as the kind of tea. The
engine did just what I had asked for.

A slot takes anything, and that includes the words you didn't think of. The cure is to check what
you got. I put the filler words in a file of their own, `filler.voc`, and asked:

```python
if not kind or self.voc_match(kind, "filler", exact=True):
```

A `.voc` file is a plain list of words that mean the same to you, and it is translated like everything else.
Danish has *noget* and *en kop* in its version.

## Getting help with the others

You don't have to know fourteen languages. OVOS has a translation site,
[OVOS Localize](https://openvoiceos.github.io/beta-technical-manual/ovos-localize-tutorial/), where people who speak them translate skills file by file in a
web page. What you can do is make it easy for them: keep every sentence out of
the code, and don't build sentences from pieces. "You have " + number + " cups" can't be translated into a
language that puts the number somewhere else.

## Look it up

[Resource files](https://openvoiceos.github.io/beta-technical-manual/resource-files/) · [language support](https://openvoiceos.github.io/beta-technical-manual/lang-support/) · [translating with OVOS Localize](https://openvoiceos.github.io/beta-technical-manual/ovos-localize-tutorial/) ·
[OVOS-INTENT-1](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-1.md) and [2](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-2.md)
