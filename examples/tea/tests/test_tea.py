"""The tea skill in a real ovos-core, without a microphone or a speaker."""
import threading

import pytest
from ovos_bus_client.message import Message
from ovos_bus_client.session import Session
from ovoscope import get_minicroft

SKILL = "ovos-skill-tea.guide"
PIPELINE = ["ovos-stop-pipeline-plugin-high", "ovos-converse-pipeline-plugin",
            "ovos-padatious-pipeline-plugin-high", "ovos-fallback-pipeline-plugin-medium",
            "ovos-fallback-pipeline-plugin-low"]


@pytest.fixture(scope="module")
def ovos():
    croft = get_minicroft([SKILL], default_pipeline=PIPELINE,
                          lang="en-US", secondary_langs=["da-DK"])
    skill = croft.plugin_skills[SKILL].instance
    skill.settings.clear()
    yield croft
    croft.stop()


def ask(croft, sentence, lang="en-US", answer=None):
    """Say a sentence, and give back everything OVOS said to it."""
    said, done = [], threading.Event()
    session = Session("test", lang=lang)
    session.pipeline = PIPELINE

    def say(text):
        croft.bus.emit(Message("ovos.utterance.handle", {"utterances": [text], "lang": lang},
                               {"session": session.serialize()}))

    def on_speak(message):
        said.append(message.data["utterance"])
        if message.data.get("expect_response") and answer:
            # the answer belongs to the same conversation: the session comes along
            carried = message.context["session"]
            threading.Timer(0.5, lambda: croft.bus.emit(Message(
                "ovos.utterance.handle", {"utterances": [answer], "lang": lang},
                {"session": carried}))).start()

    def on_done(message):
        if not answer or len(said) > 1:
            done.set()

    croft.bus.on("ovos.utterance.speak", on_speak)
    croft.bus.on("ovos.utterance.handled", on_done)
    say(sentence)
    done.wait(20)
    croft.bus.remove("ovos.utterance.speak", on_speak)
    croft.bus.remove("ovos.utterance.handled", on_done)
    return said


def test_no_tea_yet(ovos):
    assert ask(ovos, "is the tea ready") == ["There is no tea on the way. Shall we do something about that?"]


def test_make_green_tea(ovos):
    assert ask(ovos, "make some green tea") == ["green tea in 4 minutes."]
    assert "4" in ask(ovos, "is the tea ready")[0]


def test_asks_which(ovos):
    assert ask(ovos, "make some tea", answer="earl grey") == ["What kind of tea?", "earl grey tea in 4 minutes."]


def test_danish(ovos):
    assert ask(ovos, "lav noget grøn te", lang="da-DK") == ["grøn te om 4 minutter."]


def test_fallback_only_for_tea(ovos):
    assert ask(ovos, "the teapot is purple and sings") == ["That was something about tea, but I didn't catch what."]
    assert ask(ovos, "the car is purple and sings") == []


def test_done_counts_a_cup(ovos):
    skill = ovos.plugin_skills[SKILL].instance
    skill.settings["cups"] = 2
    said = []
    ovos.bus.on("ovos.utterance.speak", lambda m: said.append(m.data["utterance"]))
    skill.handle_done(Message("tea", {"kind": "green"}))    # as the scheduler would
    assert said == ["Your green tea is ready."]
    assert ask(ovos, "how many cups of tea have i had") == ["3 cups so far."]
