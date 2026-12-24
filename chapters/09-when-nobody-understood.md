# 9. When nobody understood

So far the skill waits for its own sentences. There are two ways to be more helpful than that.

## Fallback: may I have a go?

A **fallback** skill is offered the sentences nobody else wanted. The tea skill doesn't know what
to do with "the teapot is purple", but it can at least hear that it was about tea:

<!-- code: guide:examples/tea/ovos_skill_tea/__init__.py#TeaSkill.can_answer -->
```python
def can_answer(self, message):
    """Only sentences with tea in them."""
    return any(self.voc_match(u, "tea") for u in message.data["utterances"])
```

<!-- code: guide:examples/tea/ovos_skill_tea/__init__.py#TeaSkill.handle_fallback -->
```python
@fallback_handler(priority=80)
def handle_fallback(self, message):
    self.speak_dialog("something_about_tea")
    return True
```

`can_answer` is asked first, and should be quick. The handler then does the work, and returns `True` if it
dealt with it. The class has to be a `FallbackSkill` for this, which is still an ordinary skill in
every other way.

### The number

<!-- about: ovos-core/ovos_core/intent_services/fallback_service.py#FallbackService.match_high -->
<!-- about: ovos-core/ovos_core/intent_services/fallback_service.py#FallbackService.match_medium -->
<!-- about: ovos-core/ovos_core/intent_services/fallback_service.py#FallbackService.match_low -->
Low numbers are asked first. But the number also decides *which of the three* fallback stages in the
pipeline you belong to:

| Priority | Stage |
|---|---|
| up to 5 | high, before the medium matchers |
| 6 to 90 | medium |
| 91 and up | low, after everything else |

I got this wrong while writing the chapter. My skill had 80, my test had only the *low* stage in its pipeline, and
the skill was never asked. No error, no warning, just silence.

If you are in doubt, choose a higher number. "I don't understand" should come very last, and a
language model, which has an answer to everything, close to it.

## Common query: who knows best?

"How tall is the Eiffel Tower?" Several skills might know: an encyclopedia, a geography skill, a
search engine. First come, first served would be a poor way to choose.

**Common query** asks all of them at once. Each answers with a sentence and how sure it is, and only the
best one is read out:

```python
from ovos_workshop.decorators import common_query

@common_query()
def answer(self, phrase, lang):
    if "strong tea" in phrase:
        return "Let it brew for five minutes.", 0.8
```

<!-- about: ovos-workshop/ovos_workshop/skills/ovos.py#OVOSSkill.__handle_question_query -->
Anything under 0.5 counts as no answer. Be honest with the number. It is the only
thing the others have to go by, and a skill that is always 0.95 sure ruins it for everybody:

| | |
|---|---|
| 0.5–0.7 | reasonable, fairly sure |
| 0.7–0.9 | a good answer |
| above 0.9 | certain; use it sparingly |

It is a pipeline plugin of its own, and isn't in the default list. It has to be installed and added.

## Which one?

- You know the sentences: an **intent**.
- You know the *subject*, but not the sentences: a **fallback** with a strict `can_answer`.
- You know *facts*, and others may know them too: **common query**.

## Look it up

[Fallbacks](https://openvoiceos.github.io/beta-technical-manual/fallbacks/) · [the fallback stages](https://openvoiceos.github.io/beta-technical-manual/fallback-pipeline/) · [common query](https://openvoiceos.github.io/beta-technical-manual/common-query/) ·
[OVOS-FALLBACK-1](https://github.com/OpenVoiceOS/architecture/blob/dev/fallback.md) · [OVOS-COMMON-QUERY-1](https://github.com/OpenVoiceOS/architecture/blob/dev/common-query.md)
