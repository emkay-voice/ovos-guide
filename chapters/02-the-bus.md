# 2. The bus

In [the last chapter](01-the-journey-of-a-sentence.md) a sentence travelled through four programs
that never called each other. Everything went over the bus. This chapter is about what
travels there.

## A message

Here is a whole one:

```json
{
  "type": "ovos.utterance.handle",
  "data": {"utterances": ["how many jokes do you know"], "lang": "en-US"},
  "context": {
    "source": "kitchen",
    "destination": "skills",
    "session": {"session_id": "abc"}
  }
}
```

There is no more to it than that. The bus is a websocket, and the messages are JSON text. Anything that can open a
websocket can take part, in any language, and that is why a face on a screen can be
JavaScript while the skills are Python.

**Try it.** Ask Emkay something while this is running, and press Ctrl+C when you have seen enough:

```
bus listen ovos.intent.*
```

## Names

A name with **dots** is an event or a question: `ovos.utterance.handle`. A name with a
**colon** is addressed to one handler: `<skill_id>:count` starts that intent in that skill.

<!-- spec: msg-1.md#2.1.1 -->
You can invent dotted names for your own skill. You may not invent names with colons. The
colon is how everybody else can tell a dispatch from an event.

## Forward, reply and response

<!-- spec: msg-1.md#5.1 -->
<!-- spec: msg-1.md#5.2 -->
<!-- spec: msg-1.md#5.3 -->
You almost never make a message from nothing. You make it from the one you just got, so the
context comes along. There are three ways, and the difference is who it is for:

| | Type | From and to |
|---|---|---|
| `message.forward("a.b", data)` | `a.b` | as they were |
| `message.reply("a.b", data)` | `a.b` | swapped |
| `message.response(data)` | the old type + `.response` | swapped |

So a question from the kitchen gets a *reply* that is addressed to the kitchen, and
whatever happens further on is *forwarded* and still belongs to the kitchen. If you make a
fresh `Message` in the middle of all this, you cut the thread. That is the most common
reason for an answer coming out of the wrong speaker.

<!-- spec: msg-1.md#3.3 -->
The address is a label, not a lock. Everybody on the bus still hears everything. Keep that in
mind when we get to [more than one device](19-more-than-one.md).

## Nobody keeps track

<!-- spec: msg-1.md#5.4 -->
If you send a question, nothing guarantees an answer. The bus doesn't know that your message
*was* a question. Perhaps nobody is there who can answer. So whoever asks also decides how long
to wait, and what to do when nothing comes.

It sounds careless. In practice it is what makes the system so hard to knock over. A
program can stop, and the others carry on without it, because they never depended on it
in the first place.

## The session: whose conversation is this?

Two people talk to the same assistant from two rooms. One is in the middle of a
quiz. When the other says "stop", what should stop?

That is what the **session** in the context is for. It carries what belongs to *this*
conversation: the language, which skills have been active, whether one of them is waiting for
an answer, and even which pipeline to use.

<!-- spec: session-2.md#2.2 -->
<!-- spec: session-2.md#2.3 -->
The surprising part is where it is kept. The session named `default` is the device's own, and
OVOS looks after it. Every other session belongs to whoever is at the other end. OVOS gets it with the
question, uses it, and sends it back changed. It keeps no copy.

That means a phone can disappear for a week and then pick up its conversation where it left off. It
also means a skill shouldn't keep "what the user is doing right now" in a variable of
its own. There may be two users.

## Look it up

[The bus service](https://openvoiceos.github.io/beta-technical-manual/bus-service/) · [sessions](https://openvoiceos.github.io/beta-technical-manual/session/) · [watching the bus](https://openvoiceos.github.io/beta-technical-manual/troubleshooting-bus/) ·
[bus recipes](https://openvoiceos.github.io/beta-technical-manual/bus-recipes/) · [OVOS-MSG-1](https://github.com/OpenVoiceOS/architecture/blob/dev/msg-1.md)
