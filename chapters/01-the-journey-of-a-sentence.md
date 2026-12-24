# 1. The journey of a sentence

You say: *"Hey Emkay, how many jokes do you know?"* A moment later a voice
answers: *"I know 229 jokes. Teach me one, and it'll be 230!"*

This chapter follows that sentence all the way round. We take it slowly, because
once you have seen one sentence go through OpenVoiceOS, the rest of the system is
mostly variations on it.

The skill in the example is Emkay's joke skill, `ovos-skill-knockknock`. It is an
ordinary OVOS skill and runs on any OVOS. Everything else here is OVOS itself.

> **Try it as you read**, in [the book's own Emkay](00-before-you-start.md#trying-things). The places marked
> **Try it** are commands for the terminal in it. `sh ~/scripts/01-journey.sh` runs them all.

## Small programs that shout to each other

OVOS is not one program. On an ordinary installation it is a handful of them:

| Program | Its job |
|---|---|
| `ovos-messagebus` | carries messages between all the others |
| `ovos-dinkum-listener` | microphone in, text out |
| `ovos-core` | works out what you meant, and runs the skills |
| `ovos-audio` | text in, sound out |

None of them calls another one directly. They all connect to the **messagebus**, and
whatever one of them sends, everybody hears. A message has three parts:

- a **type**, which is just a name, such as `ovos.utterance.handle`
- **data**, what it is about
- **context**, where it came from and which conversation it belongs to

It is a noisy way to build things, and that is the point. Want a lamp that glows while
the assistant listens? Listen for the message that says so. You change nothing in the
listener, and the listener never knows you exist.

## 1. From sound to text

The listener waits for the wake word, records until you stop talking, and hands the
recording to a speech-to-text plugin. What comes back is a list of guesses. The
listener drops the empty ones, and those that speech models are known to invent out
of silence. (There is a list. *"Thanks for watching!"* is on it.) Then it tells the bus:

<!-- code: ovos-dinkum-listener/ovos_dinkum_listener/service.py#OVOSDinkumVoiceService._stt_text | from=if utts: | to=self.bus.emit -->
```python
if utts:
    lang = stt_context.get("lang") or Configuration().get("lang", "en-us")
    payload = {"utterances": utts, "lang": lang}
    self.bus.emit(Message(SpecMessage.UTTERANCE, payload, stt_context))
```

`SpecMessage.UTTERANCE` is the name `ovos.utterance.handle`. That is the listener's
whole part in the story. It has no idea what a joke is.

It also means that **nothing after this point knows there was a microphone**. Put the
same message on the bus from a terminal, a phone or a test, and OVOS answers just the
same.

**Try it.** Be the listener yourself, and put the message on the bus:

<!-- said: emit-question -->
```
emkay@app:~$ bus emit ovos.utterance.handle '{"utterances": ["how many jokes do you know"], "lang": "en-US"}'
sent ovos.utterance.handle
```

Emkay answers out loud. You never touched the microphone.

> **In Emkay** the web page owns the microphone, so dinkum can't run there. Emkay has
> a small listener of its own that puts the same message on the bus (still under its old
> name, see *Two names for the same thing*). Because the message is the contract, ovos-core
> can't tell the difference.

## 2. Tidying up

In ovos-core the `IntentService` picks the message up.

<!-- about: ovos-core/ovos_core/intent_services/service.py#IntentService._handle_transformers -->
<!-- about: ovos-core/ovos_core/intent_services/service.py#IntentService.disambiguate_lang -->
<!-- about: ovos-core/ovos_core/intent_services/service.py#IntentService.handle_utterance -->
First the **utterance transformers** get a turn: plugins that may rewrite the text before
anyone tries to understand it. One of them can also cancel the sentence altogether, and
then the journey ends here.

Then it settles which language you spoke. Several parts may have an opinion, so there
is an order: what the speech recognition said, then what was asked for, then what was
detected, and otherwise the default. A language you haven't enabled is ignored.

## 3. Who wants this one?

Now the real question: which skill should answer? OVOS doesn't have *one* way to decide.
It has a **pipeline**, a list of matchers that are asked in order. The first one with
an acceptable answer wins, and the rest are never asked.

<!-- about: ovos-config/ovos_config/mycroft.conf#pipeline -->
The order in the default configuration tells you a lot about how OVOS thinks:

1. **Stop** comes first. "Stop" must always work.
2. **Converse** is next: is a skill in the middle of a conversation with you?
3. Then the **confident** matchers. Media, and Padatious and Adapt, which compare your
   sentence with what the skills have said they understand.
4. After them the less certain versions of the same matchers.
5. **Fallbacks**, skills willing to have a go at anything. Some get in between the steps
   above, but the most general ones come at the very end.

Our sentence is caught by Padatious, because the joke skill has a file named
`count.intent` with lines like these:

```
how many jokes (do you know|can you tell|have you learned)
how many jokes do you have
```

You never have to say it precisely like that. The lines are examples to learn from, not
passwords.

**Try it.** What happens to a sentence that means nothing? `xray` asks a question and shows
where it went:

<!-- said: nobody -->
```
emkay@app:~$ xray "blorp zorp quux"
💬 “blorp zorp quux”  en-US
    0.27s  🎯 ovos-skill-fallback-unknown.openvoiceos → ovos.skills.fallback.ovos-skill-fallback-unknown.openvoiceos.request  (ovos-fallback-pipeline-plugin)
    0.27s  ↪ ovos-skill-fallback-unknown.openvoiceos
    0.28s  ▶ 
    0.30s  🗣 “You might have to say that a different way.”
    1.09s  ✓ done
   → taken by ovos-skill-fallback-unknown.openvoiceos  · 1.09s
```

Everybody said no, all the way down to the last fallback. And look who answers: even
*"I don't understand"* is a skill. You could write a funnier one.

A matcher that crashes is logged and treated as "no match". One broken plugin shouldn't
make the whole assistant deaf.

## 4. Over to the skill

ovos-core now does two things that are easy to mix up. It **announces** the match with
`ovos.intent.matched`, which is for anyone who is curious. Then it **dispatches**: it
sends the message that really starts the skill. That one is named after the skill and
the intent, `<skill_id>:count`.

<!-- about: ovos-core/ovos_core/intent_services/service.py#IntentService._dispatch_match -->
<!-- code: ovos-core/ovos_core/intent_services/dispatcher.py#IntentDispatcher.dispatch | from=# §8.1: start | to=self.bus.emit(dispatch_msg) -->
```python
# §8.1: start immediately before invoking (dispatching) the handler
with HANDLER_START_EMIT.measure():
    self.bus.emit(dispatch_msg.forward(
        SpecMessage.INTENT_HANDLER_START,
        {"skill_id": skill_id, "intent_name": intent_name}))
# §7: the dispatch itself
with HANDLER_DISPATCH_EMIT.measure():
    self.bus.emit(dispatch_msg)
```

So a skill isn't *called* either. It hears its name on the bus like everybody else. In
the skill, all of that is hidden behind one decorator:

<!-- code: ovos-skill-knockknock/__init__.py#KnockKnockSkill.handle_count -->
```python
@intent_handler("count.intent")
def handle_count(self, message):
    count, family = self.book.count(self.lang)
    self._say("count" if family else "count_none", count=count, family=family, more=count + 1)
```

**Try it.** Ask the real question, and watch the skill take it:

![Emkay Terminal: xray shows the joke skill taking the question](../images/question.png)

`KnockKnockSkill.handle_count` is the function above. The times are counted from when the
question was asked, and the first question after a start is slower than the rest.

`self.book` is the joke book. `_say` is the skill's own little helper: it finds the
sentence in your language, fills in the numbers and calls `self.speak()`.

## 5. From text to sound

`speak()` makes no sound. You have probably guessed what it does:

<!-- code: ovos-workshop/ovos_workshop/skills/ovos.py#OVOSSkill.speak | from=# grab message | to=m.context["skill_id"] -->
```python
# grab message that triggered speech so we can keep context
message = dig_for_message()
m = message.forward(SpecMessage.SPEAK, data) if message \
    else Message(SpecMessage.SPEAK, data)
m.context["skill_id"] = self.skill_id
```

It sends `ovos.utterance.speak`. The interesting word is `forward`. The new message is made
*from the one that started the skill*, so the context comes along. That is how
an answer finds its way back to the kitchen when the question was asked in the kitchen,
though the skill never thought about kitchens.

<!-- about: ovos-audio/ovos_audio/service.py#PlaybackService.handle_speak -->
<!-- about: ovos-audio/ovos_audio/playback.py#PlaybackThread.end_audio -->
`ovos-audio` hears it. **Dialog transformers** may reword the sentence, a text-to-speech
plugin turns it into sound, and the sound is queued and played. Around the playback it
sends `ovos.audio.output.started` and `ovos.audio.output.ended`, which is what a face on a
screen uses to move its mouth. If the skill asked a question, `ovos.mic.listen` follows,
and the microphone opens again without a wake word.

**Try it.** Skip the skill, and the whole of ovos-core with it:

<!-- said: emit-speak -->
```
emkay@app:~$ bus emit ovos.utterance.speak '{"utterance": "I am not a skill", "lang": "en-US"}'
sent ovos.utterance.speak
```

It says it, because `ovos.utterance.speak` is all it takes. Who sent it makes no difference.

## The whole trip

This is not a drawing of how it ought to work. It is a recording of our sentence going
through a real ovos-core with one skill installed, a short pipeline, and no microphone or
speaker. Every message is there, in order:

<!-- trace: how-many-jokes -->
| | Message |
|---|---|
| 1 | `ovos.utterance.handle` |
| 2 | `<skill_id>.activate` |
| 3 | `ovos.intent.matched` |
| 4 | `ovos.intent.handler.start` |
| 5 | `<skill_id>:count` |
| 6 | `mycroft.skill.handler.start` |
| 7 | `ovos.utterance.speak` |
| 8 | `mycroft.skill.handler.complete` |
| 9 | `ovos.intent.handler.complete` |
| 10 | `ovos.utterance.handled` |

*Recorded with ovos-core 3.8.1a1, ovos-workshop 9.10.23a1, ovos-spec-tools 1.20.1a1, ovos-bus-client 2.12.7a3, ovos-skill-knockknock 0.1.1a1.*
<!-- /trace -->

Three things are worth noticing:

- **There are two pairs of start and complete.** The `ovos.intent.handler.*` ones are
  ovos-core's, and follow the specification. The `mycroft.skill.handler.*` ones come from
  the skill framework and are older than OVOS itself.
- **"Handled" doesn't mean "finished talking".** `speak()` doesn't wait unless you ask it
  to, so the last message can arrive while the voice is still in the middle of the sentence.
- **`ovos.utterance.handled` always comes**, also when nobody understood you. If you
  build something that waits for OVOS to be done with a sentence, wait for that one.

## Two names for the same thing

<!-- about: ovos-spec-tools/ovos_spec_tools/messages.py#MIGRATION_MAP -->
<!-- about: ovos-spec-tools/ovos_spec_tools/messages.py#NamespaceTranslator.counterpart_topics -->
Search the web for this and you will find other names: `recognizer_loop:utterance` for
`ovos.utterance.handle`, and plain `speak` for `ovos.utterance.speak`. Those are the names
from Mycroft, where all this began.

OVOS is moving to names from a written specification. During the move the bus client
translates: send one, and the other is sent too. Old skills keep working, and this book uses the
new names. The recording was made with the translation switched off, or you would have
seen many of the messages twice.

## See it for yourself

Emkay has an x-ray that shows this journey for any sentence you give it. Ask your question,
close the terminal, open *What happened?* in the top left corner, and press *X-ray: how
Emkay understood it*:

![The x-ray: heard, understood, left the house, said](../images/xray.png)

The second box is the pipeline from section 3. Padatious won, some others were asked first and
had no guess, and the rest were never needed. Your list has more names in it than the default
one, because Emkay adds a few matchers of its own.

Press *Show the code* under "Answered by":

![The x-ray with the skill's own code unfolded](../images/xray-code.png)

There is the function from section 4 again, this time read out of the program that is running.
You can do this with every sentence and every skill. It is the quickest way there is to learn
how somebody else did it.

Now ask for a joke. Emkay asks *you* something in the middle, and waits for the
answer. How can a skill wait, when all it can do is listen for messages? That is what the
chapter on conversations is about.
