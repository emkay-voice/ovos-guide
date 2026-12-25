"""A real Emkay in a headless Chrome, with a terminal you can type in. Each book's shots.py uses it.
Needs Chrome and `pip install playwright`."""
import os, pathlib, subprocess, sys, time
from contextlib import contextmanager
from playwright.sync_api import sync_playwright

TOOLS = pathlib.Path(__file__).resolve().parent
T0 = time.time()


def log(m):
    print(f"[{time.time() - T0:.0f}s] {m}", flush=True)


class Emkay:
    def __init__(self, page, out):
        self.page, self.js, self.out = page, page.evaluate, out

    def until(self, expr, seconds, what):
        for _ in range(int(seconds * 2)):
            if self.js(expr):
                return
            time.sleep(.5)
        self.page.screenshot(path=str(self.out / "_stuck.png"))
        raise TimeoutError(what)

    def start(self, link):
        self.page.goto(link, timeout=120000)
        # a profile from a link asks first
        go = "[...document.querySelectorAll('button')].find((b) => b.offsetParent && b.textContent.trim() === 'Start it')"
        self.until(f"!!{go}", 60, "the profile's card")
        self.page.screenshot(path=str(self.out / "profile-card.png"))
        self.js(f"{go}.click()")
        self.until("!!document.getElementById('start') && !document.getElementById('start').hidden", 420, "OVOS boot")
        log("booted")
        self.js("document.getElementById('start').click()")
        self.until("!!document.getElementById('terminal') && !document.getElementById('terminal').hidden", 400, "the terminal")
        self.until("window.emkay.terminal.screen().includes('emkay@app')", 90, "the prompt")
        time.sleep(40)                       # the first compile of the intents
        self.page.screenshot(path=str(self.out / "profile.png"))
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
            (self.out / f"{name}.txt").write_text(text + "\n")
        if picture:
            x, y, w = self.js("(() => { const r = document.getElementById('terminal').getBoundingClientRect(); return [r.x, r.y, r.width]; })()")
            self.page.screenshot(path=str(self.out / f"{name}.png"), clip={"x": x, "y": y, "width": w, "height": min(760, 40 + 16 * (len(got) + 2))})
        print(text, flush=True)
        return text

    def xray(self, name):
        r = self.js("""(() => { let e = [...document.querySelectorAll('*')].find((e) => !e.children.length && e.textContent.trim() === 'How Emkay understood it');
            while (e && e.getBoundingClientRect().height < 300) e = e.parentElement;
            const r = e.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; })()""")
        self.page.screenshot(path=str(self.out / f"{name}.png"), clip=dict(zip(("x", "y", "width", "height"), r)))


@contextmanager
def emkay(book):
    """An Emkay that isn't started yet, and the link to the book's own profile."""
    link = subprocess.run([sys.executable, str(TOOLS / "profile.py"), book.name, "--link"], capture_output=True, text=True, check=True).stdout.strip()
    proxy = os.environ.get("HTTPS_PROXY")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"),
                              proxy={"server": proxy} if proxy else None,
                              args=["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream",
                                    "--use-fake-ui-for-media-stream", "--enable-unsafe-swiftshader"])
        try:
            yield Emkay(b.new_context(viewport={"width": 1280, "height": 800}, locale="en-US").new_page(), book / "images"), link
        finally:
            b.close()
