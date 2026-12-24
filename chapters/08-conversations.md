# 8. Conversations

At the end of chapter 1 we had a riddle. A skill can only listen for messages, so how can it ask
you something and wait for the answer?

## Asking

In the code it looks like nothing at all:

<!-- code: guide:examples/tea/ovos_skill_tea/__init__.py#TeaSkill.handle_make -->
```python
@intent_handler("make.intent")
def handle_make(self, message):
    """"Make some green tea", or just "make some tea"."""
    kind = message.data.get("kind")
    if not kind or self.voc_match(kind, "filler", exact=True):
        kind = self.get_response("which_tea", num_retries=0)
    if not kind:
        self.speak_dialog("no_answer")
        return
    self.brew(kind)
```

`get_response` speaks the question, opens the microphone, and comes back with what you said. Or
with `None`, if you said nothing.

**Try it.** Say *"make some tea"* to Emkay, and answer the question.

## What happens underneath

<!-- about: ovos-workshop/ovos_workshop/skills/ovos.py#OVOSSkill.get_response -->
<!-- about: ovos-core/ovos_core/intent_services/converse_service.py#ConverseService.match -->
1. The skill writes in the *session* that it is waiting for an answer.
2. It speaks, with `expect_response`, so ovos-audio opens the microphone afterwards.
3. Then it waits. Its handler is still running, somewhere in the middle.
4. You say "earl grey". It arrives as any other sentence, as `ovos.utterance.handle`.
5. In the pipeline, **converse** is second in the list. It looks in the session, sees who is waiting,
   and gives the sentence to that skill before anyone tries to understand it.

So the answer goes through the same door as every question. "Earl grey" would have meant nothing to
Padatious. It never gets that far.

And number one in the list is **stop**. You can always get out.

## Yes, no and one of these

Two questions are so common that they have their own methods:

```python
if self.ask_yesno("another_cup") == "yes":
    ...

kind = self.ask_selection(["green", "earl grey", "chamomile"], "which_tea")
```

`ask_yesno` knows that "yeah", "sure" and "go on then" are all yes, in the languages it has been
taught. It returns `"yes"`, `"no"`, or whatever else was said. That third case is real, so handle it.

`ask_selection` reads the options out, and takes "the second one" for an answer.

## Being in a conversation without asking

Sometimes there is no question. A skill has just done something, and for a little while
certain words mean something they normally don't. The fart skill has the best example I
know. For two minutes after a fart, "yuck!" is a comment on it:

<!-- code: ovos-skill-fart/__init__.py#FartSkill.can_converse -->
```python
def can_converse(self, message: Message) -> bool:
    return self.recently_farted() and self._is_yuck(message)
```

<!-- code: ovos-skill-fart/__init__.py#FartSkill.converse -->
```python
def converse(self, message: Message) -> bool:
    # asked again: older ovos-core calls converse without can_converse first
    if not self.can_converse(message):
        return False
    self._react_to_smell()
    return True
```

That is the **converse** method. Skills that were active recently are asked, newest first,
*is this one for you?* before the ordinary matching starts. Say no quickly and nearly always. A skill that says yes
too easily makes the whole assistant feel deaf.

Knock-knock jokes are built like this, and so are quizzes, games and adventures. The rule is the same for all of
them: take what is clearly yours, and let the rest go by.

## Waiting costs something

While a handler waits in `get_response`, it holds on to a thread. That is fine for a question about
tea. For a chess game that lasts an evening it isn't. There, remember where you were, return
at once, and use `converse` to take the next move when it comes.

> **In Emkay** Python has only one thread. If a skill truly blocked, the whole page would
> stand still. Newer browsers can pause Python in the middle of a function and go on later, and
> Emkay uses that, so `get_response` works as you see it here.

## Look it up

[Asking questions](https://openvoiceos.github.io/beta-technical-manual/prompts/) · [converse](https://openvoiceos.github.io/beta-technical-manual/converse/) · [the converse stage](https://openvoiceos.github.io/beta-technical-manual/converse-pipeline/) ·
[a conversational game](https://openvoiceos.github.io/beta-technical-manual/recipe-conversational-game/) · [OVOS-CONVERSE-1](https://github.com/OpenVoiceOS/architecture/blob/dev/converse.md)
