"""Run the book's scripts and experiments in a real Emkay, started from the
book's own profile, and keep the answers and the pictures.

  python tools/shots.py [--keep-going]      needs Chrome and `pip install playwright`

Writes images/*.txt (what the terminal said) and images/*.png. Ends with an
error when a script says something isn't as the book says.
"""
import json, os, pathlib, subprocess, sys, time
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "images"
QUESTION = "how many jokes do you know"
T0 = time.time()


def log(m):
    print(f"[{time.time() - T0:.0f}s] {m}", flush=True)


class Emkay:
    def __init__(self, page):
        self.page, self.js = page, page.evaluate

    def until(self, expr, seconds, what):
        for _ in range(int(seconds * 2)):
            if self.js(expr):
                return
            time.sleep(.5)
        self.page.screenshot(path=str(OUT / "_stuck.png"))
        raise TimeoutError(what)

    def start(self, link):
        self.page.goto(link, timeout=120000)
        # a profile from a link asks first
        go = "[...document.querySelectorAll('button')].find((b) => b.offsetParent && b.textContent.trim() === 'Start it')"
        self.until(f"!!{go}", 60, "the profile's card")
        self.page.screenshot(path=str(OUT / "profile-card.png"))
        self.js(f"{go}.click()")
        self.until("!!document.getElementById('start') && !document.getElementById('start').hidden", 420, "OVOS boot")
        log("booted")
        self.js("document.getElementById('start').click()")
        self.until("!!document.getElementById('terminal') && !document.getElementById('terminal').hidden", 400, "the terminal")
        self.until("window.emkay.terminal.screen().includes('emkay@app')", 90, "the prompt")
        time.sleep(40)                       # the first compile of the intents
        self.page.screenshot(path=str(OUT / "profile.png"))
        log("terminal open")

    def type(self, text):
        self.js("(d) => window.emkay.call('term_input', {sid: '1', data: d}).then(() => true)", text)

    def lines(self):
        """The screen, with lines the window broke joined again."""
        out = ""
        for ln in self.js("window.emkay.terminal.screen()").strip().splitlines():
            out += ln + ("" if len(ln) >= 98 else "\n")
        return out.strip().splitlines()

    def run(self, line, seconds, name=None, picture=False):
        """Type a line, wait for the prompt, and keep what came."""
        self.type("clear\r")
        time.sleep(1.5)
        self.type(line + "\r")
        time.sleep(2)
        for _ in range(int(seconds)):
            got = self.lines()
            if len(got) > 1 and got[-1].rstrip().endswith("$"):
                break
            time.sleep(1)
        got = self.lines()
        if len(got) > 1 and got[-1].rstrip().endswith("$"):
            got.pop()
        text = "\n".join(got).strip()
        if name:
            (OUT / f"{name}.txt").write_text(text + "\n")
        if picture:
            x, y, w = self.js("(() => { const r = document.getElementById('terminal').getBoundingClientRect(); return [r.x, r.y, r.width]; })()")
            self.page.screenshot(path=str(OUT / f"{name}.png"), clip={"x": x, "y": y, "width": w, "height": min(760, 40 + 16 * (len(got) + 2))})
        print(text, flush=True)
        return text

    def xray(self, name):
        r = self.js("""(() => { let e = [...document.querySelectorAll('*')].find((e) => !e.children.length && e.textContent.trim() === 'How Emkay understood it');
            while (e && e.getBoundingClientRect().height < 300) e = e.parentElement;
            const r = e.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; })()""")
        self.page.screenshot(path=str(OUT / f"{name}.png"), clip=dict(zip(("x", "y", "width", "height"), r)))


def main():
    link = subprocess.run([sys.executable, str(ROOT / "tools/profile.py"), "--link"], capture_output=True, text=True, check=True).stdout.strip()
    proxy = os.environ.get("HTTPS_PROXY")
    wrong = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"),
                              proxy={"server": proxy} if proxy else None,
                              args=["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream",
                                    "--use-fake-ui-for-media-stream", "--enable-unsafe-swiftshader"])
        e = Emkay(b.new_context(viewport={"width": 1280, "height": 800}, locale="en-US").new_page())
        try:
            e.page.goto("https://emkay.ai/atlas/#say=" + QUESTION.replace(" ", "%20"), timeout=90000); time.sleep(12)
            e.page.screenshot(path=str(OUT / "atlas-follow.png"))
            e.start(link)
            say = json.dumps({"utterances": [QUESTION], "lang": "en-US"})
            e.run(f"bus emit ovos.utterance.handle '{say}'", 5, "emit-question"); time.sleep(6)
            e.run('xray "blorp zorp quux"', 40, "nobody")
            e.run("bus emit ovos.utterance.speak '" + json.dumps({"utterance": "I am not a skill", "lang": "en-US"}) + "'", 5, "emit-speak"); time.sleep(4)
            e.run(f'xray "{QUESTION}"', 40, "question", picture=True)
            e.run(f'xray why "{QUESTION}" ovos-skill-date-time.openvoiceos', 40, "why")
            for script in sorted(ROOT.glob("scripts/[0-9]*.sh")):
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
        finally:
            b.close()
    print("not as the book says: " + ", ".join(wrong) if wrong else "all scripts as the book says")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
