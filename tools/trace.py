"""Record a sentence's journey through a real ovos-core, for the guide.

Runs ovos-core with one skill in ovoscope's in-process harness (no microphone,
no speaker) and writes every bus message, in order, to a JSON file.
"""
import json, sys, random
from importlib.metadata import version

def main(utterance, skill, out):
    random.seed(1)
    from ovoscope import get_minicroft
    from ovos_bus_client.message import Message
    from ovos_bus_client.session import Session
    croft = get_minicroft([skill], default_pipeline=[
        "ovos-stop-pipeline-plugin-high", "ovos-converse-pipeline-plugin",
        "ovos-padatious-pipeline-plugin-high", "ovos-adapt-pipeline-plugin-high",
        "ovos-fallback-pipeline-plugin-low"], emit_legacy=False, modernize=False)
    seen = []
    import threading
    done = threading.Event()
    def hear(raw):
        m = Message.deserialize(raw)
        seen.append(m)
        if m.msg_type == "ovos.utterance.handled":
            done.set()
        # stand in for ovos-audio: every sentence is "spoken" at once
    croft.bus.on("message", hear)
    s = Session("guide", lang="en-US")
    s.pipeline = ["ovos-stop-pipeline-plugin-high", "ovos-converse-pipeline-plugin",
        "ovos-padatious-pipeline-plugin-high", "ovos-adapt-pipeline-plugin-high",
        "ovos-fallback-pipeline-plugin-low"]
    croft.bus.emit(Message("ovos.utterance.handle", {"utterances": [utterance], "lang": "en-US"},
        {"session": s.serialize(), "source": "listener", "destination": ["skills"]}))
    ok = done.wait(40)
    croft.stop()
    steps = [{"type": m.msg_type, "source": m.context.get("source"),
              "destination": m.context.get("destination"),
              "skill_id": m.context.get("skill_id"),
              "data": m.data} for m in seen]
    json.dump({"utterance": utterance, "skill": skill, "finished": ok,
               "versions": {p: version(p) for p in ("ovos-core", "ovos-workshop", "ovos-spec-tools", "ovos-bus-client", skill.split(".")[0])},
               "steps": steps}, open(out, "w"), indent=1, default=str)
    print("finished", ok)
    for x in steps: print(x["type"], "|", x["source"], "->", x["destination"], "|", x["skill_id"], "|", json.dumps(x["data"], default=str)[:230])

if __name__ == "__main__":
    main(*sys.argv[1:4])
