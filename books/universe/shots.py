"""Run the book's scripts and experiments in a real Emkay, started from the
book's own profile, and keep the answers and the pictures.

  python books/universe/shots.py

Writes images/*.txt (what the terminal said) and images/*.png. Ends with an
error when a script says something isn't as the book says.
"""
import json, pathlib, sys, time

BOOK = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(BOOK.parent.parent / "tools"))
from emkay import emkay, log
OUT = BOOK / "images"
QUESTION = "how many jokes do you know"


def main():
    wrong = []
    with emkay(BOOK) as (e, link):
        e.page.goto("https://emkay.ai/atlas/#say=" + QUESTION.replace(" ", "%20"), timeout=90000); time.sleep(12)
        e.page.screenshot(path=str(OUT / "atlas-follow.png"))
        e.start(link)
        say = json.dumps({"utterances": [QUESTION], "lang": "en-US"})
        e.run(f"bus emit ovos.utterance.handle '{say}'", 5, "emit-question"); time.sleep(6)
        e.run('xray "blorp zorp quux"', 40, "nobody")
        e.run("bus emit ovos.utterance.speak '" + json.dumps({"utterance": "I am not a skill", "lang": "en-US"}) + "'", 5, "emit-speak"); time.sleep(4)
        e.run(f'xray "{QUESTION}"', 40, "question", picture=True)
        e.run(f'xray why "{QUESTION}" ovos-skill-date-time.openvoiceos', 40, "why")
        for script in sorted(BOOK.glob("scripts/[0-9]*.sh")):
            text = e.run(f"sh ~/scripts/{script.name}", 150, f"run-{script.stem}", picture=script.stem.startswith("05"))
            log(script.name)
            if "not as the book says" in text or "command not found" in text:
                wrong.append(script.name)
        e.type("exit\r"); time.sleep(3)
        e.js("window.emkay.call('say', {text: '%s'}).then(() => true)" % QUESTION); time.sleep(8)
        e.js("window.emkay.xray.show()"); time.sleep(3)
        e.xray("xray")
        e.js("[...document.querySelectorAll('button')].filter((b) => b.offsetParent && b.textContent.includes('Show the code'))[0].click()"); time.sleep(4)
        e.page.set_viewport_size({"width": 1280, "height": 1100}); time.sleep(1)
        e.xray("xray-code")
    print("not as the book says: " + ", ".join(wrong) if wrong else "all scripts as the book says")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
