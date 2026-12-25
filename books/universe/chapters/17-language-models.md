# 17. What about language models?

You may have wondered why nobody has said "AI" until now. Can't one big model do all of this?

It can do a lot of it, and OVOS is happy to use one. The question is *where in the list* it goes.

## Skills first

A language model always has an answer. That is its strength, and it is why it shouldn't be asked first.
"What time is it?" has a correct answer, and there is a skill that knows it. A model will give you *an*
answer, slower, and sometimes a wrong one in the same friendly voice.

So the usual place is near the end. The skills take what they know. What is left over goes to the model, which is
good at just that: the odd questions, the follow-ups, the chat.

That is a choice and not a law of nature. Move one line in the pipeline, and the model comes first.

## Personas

A **persona** is somebody to talk to. It has a name, a manner, and one or more things behind it that can
answer. It is a small JSON file in `~/.config/ovos_persona`:

```json
{
  "name": "Grandfather",
  "handlers": ["ovos-chat-openai-plugin"],
  "ovos-chat-openai-plugin": {
    "api_url": "http://my-own-server:8080/v1",
    "key": "none",
    "model": "llama3.1:8b",
    "system_prompt": "You are an old sailor. You answer in two sentences and you never use a list."
  }
}
```

Three things to notice.

**The address can be your own.** "OpenAI" here is only the name of the way they talk to each other. Many
programs you can run at home speak it.

**The system prompt has the voice in mind.** Models love lists and headings, and those sound awful when read aloud. *Answer
in two sentences* is the most important line in the file.

**There can be more than one handler.** They are tried in order, and they needn't be models at all. A
persona can be an encyclopedia, a dictionary and an old-fashioned chatbot in a row.

You can talk to a persona for a while, and it keeps the conversation until you send it away.
<!-- spec: persona.md#2 -->

## Letting it do things

A model can only talk. With **tools** it can also *do*: look something up, or read a sensor. A toolbox is
a plugin that describes each tool so the model can read what it is for and what it needs.

Be a little old-fashioned here. A skill does what it was programmed to do. A model does what
seemed likely. Give it tools for looking first, and think twice about the ones that change something.

## What leaves the house

If the model is a server you don't own, then everything that no skill understood is sent there. That is
exactly the pile where the strangest, most private sentences end up. Decide it on purpose.

## Look it up

[Personas](https://openvoiceos.github.io/beta-technical-manual/personas/) · [the persona stage](https://openvoiceos.github.io/beta-technical-manual/persona-pipeline/) · [tools](https://openvoiceos.github.io/beta-technical-manual/tool-plugins/) ·
[an LLM as a fallback](https://openvoiceos.github.io/beta-technical-manual/recipe-llm-fallback/) · [OVOS-PERSONA-1](https://github.com/OpenVoiceOS/architecture/blob/dev/persona.md)
