# 10. Does it work?

Testing a voice skill by talking to it gets old after about ten minutes. You feel silly, you say it a
little differently each time, and you never test the thing that broke yesterday.

It turns out that the bus gives us testing almost for free. A test is just one more thing that
puts a message on the bus and listens.

## A whole OVOS in a test

[ovoscope](https://openvoiceos.github.io/beta-technical-manual/ovoscope-overview/) starts a real ovos-core inside the test, with your skill and without a
microphone or a speaker. This is how the tea skill is started:

<!-- code: guide:examples/tea/tests/test_tea.py#ovos -->
```python
@pytest.fixture(scope="module")
def ovos():
    croft = get_minicroft([SKILL], default_pipeline=PIPELINE,
                          lang="en-US", secondary_langs=["da-DK"])
    skill = croft.plugin_skills[SKILL].instance
    skill.settings.clear()
    yield croft
    croft.stop()
```

With a small helper that says a sentence and collects the answers, the tests read like
conversations:

<!-- code: guide:examples/tea/tests/test_tea.py#test_make_green_tea -->
```python
def test_make_green_tea(ovos):
    assert ask(ovos, "make some green tea") == ["green tea in 4 minutes."]
    assert "4" in ask(ovos, "is the tea ready")[0]
```

<!-- code: guide:examples/tea/tests/test_tea.py#test_asks_which -->
```python
def test_asks_which(ovos):
    assert ask(ovos, "make some tea", answer="earl grey") == ["What kind of tea?", "earl grey tea in 4 minutes."]
```

<!-- code: guide:examples/tea/tests/test_tea.py#test_danish -->
```python
def test_danish(ovos):
    assert ask(ovos, "lav noget grøn te", lang="da-DK") == ["grøn te om 4 minutter."]
```

The second is the trap from chapter 6. The third is why I dare to change anything in the
English files.

These are the tests I ran on the skill in this book. Both mistakes I have told you about were
found by them and not by me.

## Test what it leaves alone

The most important test for a fallback is the sentence it should *not* take:

<!-- code: guide:examples/tea/tests/test_tea.py#test_fallback_only_for_tea -->
```python
def test_fallback_only_for_tea(ovos):
    assert ask(ovos, "the teapot is purple and sings") == ["That was something about tea, but I didn't catch what."]
    assert ask(ovos, "the car is purple and sings") == []
```

A skill that answers when it shouldn't is worse than one that stays quiet. The first annoys
everybody in the house, and the second only you.

## Don't wait four minutes

The tea takes four minutes. The test doesn't:

<!-- code: guide:examples/tea/tests/test_tea.py#test_done_counts_a_cup -->
```python
def test_done_counts_a_cup(ovos):
    skill = ovos.plugin_skills[SKILL].instance
    skill.settings["cups"] = 2
    said = []
    ovos.bus.on("ovos.utterance.speak", lambda m: said.append(m.data["utterance"]))
    skill.handle_done(Message("tea", {"kind": "green"}))    # as the scheduler would
    assert said == ["Your green tea is ready."]
    assert ask(ovos, "how many cups of tea have i had") == ["3 cups so far."]
```

It calls the method the scheduler would have called. That the scheduler can tell the time is
somebody else's test.

## Among the others

Your skill passes all its tests and still loses its sentence to somebody else's skill once they are
installed together. That can't be seen from inside your own repo.

The answer is to write down a handful of sentences that *must* reach your skill, and try them in
an assistant that has everything installed. In the emkay-voice skills we call them **golden
utterances**, and every skill has a file of them. Nobody can keep a hundred skills apart in their
head. A list can.

[OVOS Atlas](22-finding-your-way.md) does it for everybody's skills, every night. It has a list of the
sentences that two skills both think are theirs.

And if you would rather see it than read about it, [Emkay Code](https://dev.emkay.ai/code/) can stop the skill at a breakpoint while it is
answering you.

And when it goes wrong anyway, you have `xray why` from [chapter 3](03-understanding.md).

## Look it up

[Testing your skill](https://openvoiceos.github.io/beta-technical-manual/testing-your-skill/) · [ovoscope](https://openvoiceos.github.io/beta-technical-manual/ovoscope-overview/) · [debugging intents](https://openvoiceos.github.io/beta-technical-manual/debugging-intent-matching/)
