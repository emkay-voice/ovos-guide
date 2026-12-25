# 11. Everything is a plugin

Part 3 leaves the skills and looks at the rest. It begins with a confession: there isn't much
rest. Nearly everything that does any work in OVOS is a plugin. The programs from chapter 1 are mostly
frames to put plugins in.

## The same trick again

You have already seen how it works. In chapter 5 the tea skill was found because its package said:

```toml
[project.entry-points."opm.skill"]
"ovos-skill-tea.guide" = "ovos_skill_tea:TeaSkill"
```

Change the name of the group, and it is another kind of plugin:

| Group | What it does |
|---|---|
| `opm.skill` | answers you |
| `opm.stt`, `opm.tts` | turns speech into text, and text into speech |
| `opm.wake_word` | hears its name |
| `opm.pipeline` | decides who gets the sentence |
| `opm.transformer.text`, `opm.transformer.dialog` … | changes things on the way through |
| `opm.phal` | talks to hardware and to the house |
| `opm.media.provider` | knows where the music is |

There are more than sixty kinds. **OPM**, the OVOS plugin manager, knows them all. It finds the
packages, loads them, and gives each kind a base class so you can see what you need to fill in.

## Choosing one

Installing a plugin usually isn't enough. For most kinds you also say which one to use, in
`mycroft.conf`:

```json
{
  "stt": {"module": "ovos-stt-plugin-server"},
  "tts": {"module": "ovos-tts-plugin-server"}
}
```

That is all it takes to change the assistant's ears or its voice. No other part notices.

Your own file only holds what you want *different*. OVOS lays it on top of the defaults. It is worth a
look at the whole pile once, with `ovos-config show`. In Emkay Terminal you can do it too.

## What a contract looks like

Here is everything a voice must be able to do:

```python
class MyVoice(TTS):
    def get_tts(self, sentence, wav_file, lang=None, voice=None):
        ...            # write the sound in wav_file
        return wav_file, None
```

Take a sentence, write a sound file. How you do it is your own business: a neural network, a server
on the other side of the world, or your own voice reading numbers from a tape. As long as you
keep that small promise, every skill in the world can speak with it.

I find this the most beautiful thing in OVOS. The promises are small, so the parts are
free.

## When to make one

- It should answer people: make a **skill**.
- It should work for *every* skill: make a **plugin**.

If you catch yourself writing the same thing in your third skill, it wanted to be a plugin.

## Look it up

[The plugin manager](https://openvoiceos.github.io/beta-technical-manual/plugin-manager/) · [every type](https://openvoiceos.github.io/beta-technical-manual/plugin-types-reference/) · [choosing plugins](https://openvoiceos.github.io/beta-technical-manual/choosing-plugins/) ·
[configuration](https://openvoiceos.github.io/beta-technical-manual/config/)
