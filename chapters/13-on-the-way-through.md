# 13. On the way through

Some things don't belong in any skill. Fixing the same misheard word every time. Translating. Being a
pirate.

For those, OVOS has **transformers**. They sit *between* the steps from chapter 1, and change what passes
by.

## Six places to stand

<!-- spec: transformer.md#2 -->
| Where | Gets | Good for |
|---|---|---|
| audio | the recorded sound | noise, which language is spoken, whose voice it is |
| utterance | the text you said | fixing what is always misheard, translating |
| metadata | the context | adding what you know: who, where |
| intent | the match, before the skill gets it | filling in slots |
| dialog | the answer, before the voice | tone, translating back |
| tts | the finished sound | speed, effects |

There can be several in each place. They stand in line, and each gets what the one before
left behind.

## A pirate, complete

Here is a dialog transformer. The whole of it:

<!-- code: guide:examples/pirate/ovos_dialog_transformer_pirate/__init__.py#PirateTransformer -->
```python
class PirateTransformer(DialogTransformer):

    def __init__(self, name="ovos-dialog-transformer-pirate", priority=50, config=None):
        super().__init__(name, priority, config)

    def transform(self, dialog, context=None):
        ending = self.config.get("ending", "Arrr!")
        return f"{dialog} {ending}", context
```

Its package has the group `opm.transformer.dialog`, and you turn it on in `mycroft.conf`:

```json
{
  "dialog_transformers": {
    "ovos-dialog-transformer-pirate": {"ending": "Yo ho!"}
  }
}
```

Now *every* skill is a pirate, including the ones nobody has written yet. "It is ten past twelve. Yo ho!" Not one
of them knows.

It takes ten lines, and it is a joke. But look at what else fits in the same place: a transformer
that makes answers shorter at night, one that explains things more simply to a child, or one that translates, so a skill
that only knows English can answer in Danish.

Two of them make a pair. One at *utterance* that translates from your language, and one at *dialog* that translates
back, and every English skill suddenly speaks yours. Not beautifully. But it speaks.

## Changing your mind on the way

An utterance transformer has one more power: it can say *forget it*. The sentence is cancelled, a small sound
is played, and nobody tries to understand it. It is how "turn on the… no, never mind" can
work, and how an assistant can learn to ignore the television.

## A word of warning

Transformers see everything. The audio ones get the sound of the room, and the text ones get all that is
said. They run before anybody has decided whom the sentence is for. Install them as carefully as you
would hire a secretary.

## Look it up

[Transformers](https://openvoiceos.github.io/beta-technical-manual/transformer-plugins/) · [writing one](https://openvoiceos.github.io/beta-technical-manual/transformer-plugin-development/) · [dialog](https://openvoiceos.github.io/beta-technical-manual/dialog-transformers/) ·
[utterance](https://openvoiceos.github.io/beta-technical-manual/utterance-transformers/) · [translating both ways](https://openvoiceos.github.io/beta-technical-manual/bidirectional-translation/) ·
[OVOS-TRANSFORM-1](https://github.com/OpenVoiceOS/architecture/blob/dev/transformer.md)
