# 3. Understanding

Chapter 1 went quickly past the hardest thing an assistant does: working out what you meant. This
chapter goes back.

## A list of opinions

Try to write *one* program that understands everything people say to a speaker. It would have to be
very sure of "stop", creative with "play something nice", and humble about "what is the
meaning of life". Those are different jobs.

OVOS gives up on the one program. It has a list of small ones, the **pipeline**, and asks them one
at a time. A matcher gets the sentence and answers either *this one is mine, for that skill*,
or nothing.

This is the list as it comes:

<!-- code: ovos-config/ovos_config/mycroft.conf#pipeline -->
```text
ovos-stop-pipeline-plugin-high
ovos-converse-pipeline-plugin
ovos-ocp-pipeline-plugin-high
ovos-padatious-pipeline-plugin-high
ovos-adapt-pipeline-plugin-high
ovos-m2v-pipeline-high
ovos-ocp-pipeline-plugin-medium
ovos-fallback-pipeline-plugin-high
ovos-stop-pipeline-plugin-medium
ovos-padatious-pipeline-plugin-medium
ovos-adapt-pipeline-plugin-medium
ovos-fallback-pipeline-plugin-medium
ovos-fallback-pipeline-plugin-low
```

Several names are there twice or three times, ending in `high`, `medium` and `low`. It is the
same matcher, asked again with lower demands. First everybody is asked *are you
sure?*, and only when nobody is does anyone get asked *do you have a hunch?*

The order isn't about which matcher is best. It is about what a mistake costs.

## Two ways to recognise a sentence

**Padatious** learns from examples. You give it a few sentences, it trains a small neural
network for each intent, and then it can recognise sentences that look like them. It demands
0.95 to be sure, 0.8 for medium and 0.5 for low.

**Adapt** looks for words. You say that an intent needs a word for *light* and a word for *on*, and
it doesn't care about the rest of the sentence. It is older, simpler and very predictable.

Use Padatious when people say a thing in one of a handful of ways. Use Adapt when the
words matter and the order doesn't. The skills in this book use the first.

A third one in the list, **m2v**, compares the meaning of sentences with a small language model, and
can catch wordings no one thought of.

**Try it.**

```
sh ~/scripts/03-understanding.sh
```

The second question in it, *"could you tell me what time it is please"*, isn't in the clock's own
examples in that form. Something takes it anyway. Open the x-ray to see who.

## "Why didn't it answer me?"

Sooner or later you make a skill, say its sentence, and somebody else answers. `xray why` is made
for that. Here I ask why the clock didn't take a question about jokes:

<!-- said: why -->
```
emkay@app:~$ xray why "how many jokes do you know" ovos-skill-date-time.openvoiceos
💬 “how many jokes do you know”  en-US
    0.03s  🎯 ovos-skill-knockknock.emkay-voice → count  (ovos-padatious-pipeline-plugin)
    0.03s  🎯 ovos-skill-knockknock.emkay-voice → count
    0.03s  ▶ KnockKnockSkill.handle_count
    0.04s  🗣 “I know 229 jokes. Teach me one, and it'll be 230!”
    1.09s  ✓ done
   → taken by ovos-skill-knockknock.emkay-voice  · 1.09s

✗ ovos-skill-knockknock.emkay-voice took it, not ovos-skill-date-time.openvoiceos.
```

The bottom line names the skill that took it. Now you know where to look: two skills have
examples that are too alike, and one of them needs better ones.

## Context: what "it" means

"Who wrote Hamlet?" And then: "When was he born?"

The second question can't be understood alone. A skill can leave a note in the session
after the first one, saying what we are talking about, and an intent can require that such a note
is there. The notes fade after a few turns, because people change the subject without
telling anyone.

## When nobody understands

<!-- about: ovos-core/ovos_core/intent_services/service.py#IntentService.send_complete_intent_failure -->
If the whole list says no, OVOS plays its error sound and sends `ovos.intent.unmatched`. In
practice you seldom get that far. There is nearly always a fallback skill that says it
didn't understand, and, as we saw, that is a skill like any other.

## Look it up

[The pipeline](https://openvoiceos.github.io/beta-technical-manual/pipelines-overview/) · [building your own](https://openvoiceos.github.io/beta-technical-manual/building-your-pipeline/) ·
[debugging intents](https://openvoiceos.github.io/beta-technical-manual/debugging-intent-matching/) · [Padatious](https://openvoiceos.github.io/beta-technical-manual/padatious-pipeline/) · [Adapt](https://openvoiceos.github.io/beta-technical-manual/adapt-pipeline/) ·
[OVOS-PIPELINE-1](https://github.com/OpenVoiceOS/architecture/blob/dev/pipeline-1.md)
