"""Make the shelf and every book on it: python tools/build.py [--no-pdf] [book …]   ->  site/

A folder in books/ with a book.toml in it is a book. It gets a front page, a page for each chapter, a PDF and an edition,
and a place on the shelf (site/index.html). `hidden = true` in book.toml keeps it off the shelf and out of the search engines, while it
is being written; `[planned]` names the chapters that aren't there yet. What is in extra/ goes along as it is.   pip install markdown playwright; the PDFs need Chrome.

A chapter is Markdown. Two things are special:
  ```python skill      says above the code where it belongs: skill, file <name>, terminal, prompt, says or read (just to look at)
  ## Look it up        at the end, followed by links: becomes a shelf that shows where each link goes
  :::try … :::         a box. try, break, hood, mission, warn, teacher, and word: `:::word skill`
"""
import datetime, html, json, os, pathlib, re, shutil, subprocess, sys, tomllib
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
REPO, URL = "https://github.com/emkay-voice/ovos-guide", "https://emkay.ai/ovos-guide/"
SHELF = "Guides to the OVOS Universe"
look = lambda name: (ROOT / "look" / f"{name}.css").read_text()
md = lambda text: markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()


# -- what a chapter can have in it ------------------------------------------------------

BOX = {"try": ("▶", "Try it"), "word": ("🤓", "Nerd word"), "break": ("🔨", "Break it on purpose"), "hood": ("🔧", "Under the hood"),
       "mission": ("🚀", "Missions"), "warn": ("✋", "Good to know"), "teacher": ("🎓", "A teacher to talk to"),
       "blocks": ("🧩", "In Blocks")}
# ```python skill : where a piece of code belongs, said above it
WHERE = {"skill": "📄 In the skill", "file": "📄 In", "terminal": "⌨️ In the terminal", "prompt": "🐍 At Python's prompt", "says": "💬 What you get back",
         "read": "👀 Just to look at"}
ICONS = {   # where a "Look it up" link goes
    "manual": ("the manual", '<path d="M12 6.5C9.5 4.8 6.4 4.4 3 4.6v13.6c3.4-.2 6.5.2 9 1.9 2.5-1.7 5.6-2.1 9-1.9V4.6c-3.4-.2-6.5.2-9 1.9zm0 0v13.6"/>'),
    "spec": ("specification", '<path d="M6 3h8.5L19 7.500V21H6zM14 3v5h5M9 12h7M9 16h7"/>'),
    "code": ("on GitHub", '<path d="M8.5 7 3.5 12l5 5M15.5 7l5 5-5 5M13.5 4.500l-3 15"/>'),
    "emkay": ("Emkay", '<rect x="3" y="3" width="18" height="18" rx="4.5"/><circle cx="8.7" cy="10" r="1.9"/><circle cx="15.3" cy="10" r="1.9"/><path d="M9 15.300q3 2 6 0"/>'),
    "web": ("website", '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.5 5 12.5 0 18c-5-5.5-5-12.5 0-18"/>'),
}


def svg(shape):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{shape}</svg>'


def look_up(m):
    """The links at the end of a chapter, as a shelf: each with a picture of where it goes."""
    out = ""
    for url, name in re.findall(r'<a href="([^"]+)">(.*?)</a>', m[1], re.S):
        kind = ("spec" if "/architecture" in url and "github.com" in url else "manual" if "technical-manual" in url and "emkay.ai" not in url
                else "emkay" if "emkay.ai" in url else "code" if "github.com" in url else "web")
        name = name[0].upper() + name[1:] if not name.startswith(("ovos", "<")) else name
        out += f'<a href="{url}">{svg(ICONS[kind][1])}<span>{name}<small>{ICONS[kind][0]}</small></span></a>'
    lens = svg('<circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/>')
    return f'<aside class="lookup"><h2>{lens}Look it up</h2><div>{out}</div></aside>'


def box(m):
    kind, extra = m[1], m[2].strip()
    icon, name = BOX[kind]
    name = extra if kind == "break" and extra else name + (f": <em>{extra}</em>" if extra else "")
    return f'\n<div class="box {kind}{" long" if len(m[3]) > 900 else ""}"><h3><span>{icon}</span>{name}</h3>{md(m[3])}</div>\n'


# -- the edition: is there a newer one? ---------------------------------------------------

CHECK = """<script>(async()=>{const mine=%s,have=new URLSearchParams(location.search).get("have");try{
const now=await(await fetch("version.json",{cache:"no-store"})).json(),box=document.createElement("p");box.className="newer";
if(have&&have!==now.edition)box.innerHTML="You have edition "+have.replace(/[^\\w.]/g,"")+". The newest is <b>"+now.edition+"</b>, from "+now.date+". <a href='%s'>Get the new PDF</a> or see <a href='whats-new.html'>what is new</a>.";
else if(have)box.textContent="You have the newest edition, "+now.edition+".";
else if(now.edition!==mine)box.innerHTML="A newer edition of this page is out: "+now.edition+". <a href=''>Load it</a>";else return;
document.querySelector("main").prepend(box)}catch(e){}})()</script>"""


def document(title, css, body, head="", tail=""):
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title>{head}<style>{css}</style></head><body>{body}{tail}</body></html>\n')


def social(title, text, url, image):
    text = html.escape(re.sub("<.*?>", " ", text))
    return (f'<meta name="description" content="{text}"><meta property="og:title" content="{title}"><meta property="og:description" content="{text}">'
            f'<meta property="og:image" content="{image}"><meta property="og:url" content="{url}">')


class Book:
    note = "It has mistakes in it that nobody has found yet. If you find one, please"
    promise, grown, parts, moved, planned, hidden = "", [], {}, None, {}, False

    def __init__(self, folder):
        self.dir, self.slug = folder, folder.name
        self.__dict__.update(tomllib.loads((folder / "book.toml").read_text()))
        # 0.2.7: what a person set in book.toml, and how many times the book has changed (needs the whole history: fetch-depth 0)
        content = [f"books/{self.slug}/{p}" for p in ("chapters", "examples", "scripts", "images", "CHANGES.md")] + (self.moved or {}).get("also_count", [])
        self.edition += "." + (git("rev-list", "--count", "HEAD", "--", *content) or "0")
        day = datetime.date.fromisoformat(git("log", "-1", "--format=%cs", "--", *content) or str(datetime.date.today()))
        self.date = f"{day.day} {day:%B %Y}"
        self.out, self.url = OUT / self.slug, f"{URL}{self.slug}/"
        self.files = sorted((folder / "chapters").glob("*.md"))
        self.names = {}                      # page -> (number, title)
        for f in self.files:
            m = re.match(r"# (?:(\d+)\. )?(.*)", f.read_text())
            self.names[f.stem] = (m[1] or "", m[2])
        self.stamp = '<div class="stamp">DRAFT</div>' if self.draft else ""

    def name(self, page):
        number, title = self.names[page]
        return html.escape(f"{number}. {title}" if number else title)

    def render(self, text):
        text = re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)
        text = re.sub(r"^```(\w+) (skill|file|terminal|prompt|says|read)( .+)?$", lambda m:
                      f'<p class="where {m[2]}">{WHERE[m[2]]}{html.escape(m[3] or "")}</p>\n\n```{m[1]}', text, flags=re.M)
        text = re.sub(r"^:::(\w+)(.*?)\n(.*?)\n:::$", box, text, flags=re.S | re.M)
        text = text.replace("../images/", "images/")
        out = re.sub(r'href="(\d\d-[\w-]+)\.md(#[^"]*)?"', r'href="\1.html\2"', md(text))
        out = re.sub(r"<code>[^<]*</code>", lambda m: m[0].replace("\\|", "|"), out)     # GitHub wants \| in a table
        out = re.sub(r'<img alt="([^"]*)" src="(images/[^"]+)"(?: title="(full|wide)")? ?/?>', lambda m:
                     f'<a class="{m[3] or "pic"}" href="{m[2]}"><img alt="{m[1]}" src="{m[2]}"></a>', out)       # a click shows it in full
        out = re.sub(r"<h2>Look it up</h2>\s*<p>(.*?)</p>", look_up, out, flags=re.S)
        if self.look == "play":
            out = re.sub(r"<h1>(?:(\d+)\. )?(.*?)</h1>", lambda m: f'<header><b>{m[1] or "🎒"}</b><h1>{m[2]}</h1></header>', out, count=1)
        return out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")

    def toc(self, link):
        out = ""
        rows = [(p, n, t, True) for p, (n, t) in self.names.items()] + [(k, str(int(k)), t, False) for k, t in self.planned.items()]
        for page, number, title, there in sorted(rows):
            part = self.parts.get(page[:2])
            if part or not out:
                out += ("</ol>" if out else "") + (f'<p class="part">{part}</p>' if part else "") + '<ol class="toc">'
            out += (f'<li><a href="{link(page)}"><b>{number or "·"}</b><span>{html.escape(title)}</span></a></li>' if there else
                    f'<li class="soon"><b>{number}</b><span>{html.escape(title)} <i>not written yet</i></span></li>')
        return out + "</ol>"

    def colours_css(self):
        return f":root{{--a:{self.colours[0]};--b:{self.colours[1]};--on:{self.colours[2]};--sky:{self.sky};--thick:{1.2 + len(self.files) * .08:.1f}rem}}"

    def standing(self, base=""):
        return (f'<div class="book"><div class="back"></div><div class="pages"></div><div class="face"><img src="{base}images/cover.jpg" '
                f'alt="The cover of {html.escape(self.title)}">{self.stamp}</div></div>')

    # -- the pages
    def site(self):
        shutil.rmtree(self.out, ignore_errors=True)
        (self.out / "images").mkdir(parents=True)
        used = set(re.findall(r"\]\(\.\./images/([\w.-]+)", "".join(f.read_text() for f in self.files)))
        for pic in used | {"cover.jpg"}:
            shutil.copy(self.dir / "images" / pic, self.out / "images")
        if (self.dir / "extra").exists():
            shutil.copytree(self.dir / "extra", self.out, dirs_exist_ok=True)
        check, css = CHECK % (json.dumps(self.edition), self.pdf), look(self.look)
        icon = '<link rel="icon" href="../icon.svg">' + ('<meta name="robots" content="noindex">' if self.hidden else "")
        top = (f'<nav class="top"><span><a href="../index.html" title="All the guides">☰</a> &nbsp;<a href="index.html">{self.title}</a></span>'
               f'<span><a class="ed" href="whats-new.html" title="What is new in it">Edition {self.edition} · {self.date}</a>'
               + ('<a class="draft" href="index.html">DRAFT</a>' if self.draft else "") + "</span></nav>")
        pages = list(self.names)
        for i, f in enumerate(self.files):
            before = f'<a href="{pages[i-1]}.html">← {self.name(pages[i-1])}</a>' if i else "<span></span>"
            after = f'<a href="{pages[i+1]}.html">{self.name(pages[i+1])} →</a>' if i + 1 < len(pages) else "<span></span>"
            grown = ' class="grown"' if f.stem in self.grown else ""
            (self.out / f"{f.stem}.html").write_text(document(f"{self.name(f.stem)} – {self.title}", css,
                f'{top}<main{grown}>{self.render(f.read_text())}<nav class="foot">{before}{after}</nav></main>', icon, check))
        news = f'{top}<main>{self.render((self.dir / "CHANGES.md").read_text())}</main>'
        (self.out / "whats-new.html").write_text(document(f"What is new – {self.title}", css, news, icon, check))
        (self.out / "version.json").write_text(json.dumps({"edition": self.edition, "date": self.date, "draft": self.draft}) + "\n")
        note = f'<div class="note"><p><b>This is a draft.</b> {self.note} <a href="{REPO}/issues">tell me</a>.</p></div>' if self.draft else ""
        promise = f'<p class="promise">{self.promise}</p>' if self.promise else ""
        (self.out / "index.html").write_text(document(self.title, look("front") + self.colours_css(), f"""<main><nav class="top"><a href="../index.html">← All the guides</a></nav>
<div class="hero"><div class="stage">{self.standing()}</div><div><p class="who">{self.who}</p><h1>{self.title}</h1><p class="lead">{self.lead}</p>{promise}
<div class="go"><a class="first" href="{pages[0]}.html">Read it online</a><a href="{self.pdf}">Download the PDF</a></div>
<p class="small"><b>Edition {self.edition}</b>, {self.date} · <a href="whats-new.html">What is new</a></p>
<p class="small">Free, and open source. The book on the picture isn't printed. Yet.</p>{note}</div></div>
<div class="toc-all">{self.toc(lambda p: p + ".html")}</div>
<nav class="foot"><a href="{REPO}/tree/main/books/{self.slug}">This book on GitHub</a><a href="https://openvoiceos.org/">OpenVoiceOS</a><a href="https://emkay.ai/">Emkay</a></nav></main>""",
            icon + social(self.title, self.lead, self.url, self.url + "images/cover.jpg"), check))
        print(f"{self.slug}: {len(pages)} pages, edition {self.edition}")

    def print(self, chrome):
        body = ""
        for f in self.files:
            text = re.sub(r'href="(\d\d-[\w-]+)\.html(?:#[^"]*)?"', r'href="#\1"', self.render(f.read_text()))
            text = re.sub(r'<a class="(\w+)" href="images/[^"]+"><img (.*?)></a>', r'<img class="\1" \2>', text)
            text = re.sub(r'<audio[^>]* src="([^"]+)"></audio>', rf'<p class="sound">🔊 <a href="{self.url}\1">Listen to it here</a></p>', text)   # paper can't talk
            text = re.sub(r"<pre>(.*?)</pre>", lambda m: ('<pre class="long">' if m[1].count("\n") > 24 else "<pre>") + m[1] + "</pre>", text, flags=re.S)
            body += f'<section id="{f.stem}"{" class=grown" if f.stem in self.grown else ""}>{text}</section>'
        draft = "<p><b>This is a draft.</b> It has mistakes in it that nobody has found yet.</p>" if self.draft else ""
        promise = f"<p>{self.promise}</p>" if self.promise else ""
        src = self.out / "_book.html"
        src.write_text(document(self.title, look(self.look) + look(self.look + "-print"),
            f'<div class="cover"><img src="images/cover.jpg" alt="">{self.stamp}</div><main><h1>{self.title}</h1>{promise}{draft}'
            f'<p><b>Edition {self.edition}</b>, {self.date}. The book changes when OVOS does. <a href="{self.url}?have={self.edition}">Is there a newer one?</a> '
            f'It is free, and always at <a href="{self.url}">{self.url.split("//")[1]}</a>.</p><div class="contents">{self.toc(lambda p: "#" + p)}</div>{body}</main>'))
        foot = (f'<div style="font:8px Inter,Arial,sans-serif;width:100%;padding:0 17mm;display:flex;justify-content:space-between;color:#667">'
                f'<span>{self.title} · edition {self.edition}, {self.date}{" · DRAFT" if self.draft else ""}</span><span class="pageNumber"></span></div>')
        pg = chrome.new_page()
        pg.goto(src.as_uri())
        pg.evaluate("document.fonts.ready.then(() => 1)")
        pg.pdf(path=str(self.out / self.pdf), prefer_css_page_size=True, print_background=True, outline=True, tagged=True,
               display_header_footer=True, header_template="<span></span>", footer_template=foot)
        pg.close()
        src.unlink()
        print(f"{self.slug}/{self.pdf}: {(self.out / self.pdf).stat().st_size // 1024} KB")

    def old_addresses(self):
        """The book has lived somewhere else: every page there leads to the same page here."""
        old, new = OUT / self.moved["from"], f"{self.slug}/"
        for page in [*self.names, "whats-new"]:
            (old / f"{page}.html").write_text(f'<!DOCTYPE html><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{self.url}{page}.html">'
                f'<meta http-equiv="refresh" content="0;url={new}{page}.html"><a href="{new}{page}.html">The book has moved</a>\n')
        if (self.out / self.pdf).exists():
            shutil.copy(self.out / self.pdf, old / self.pdf)


START = [("The whole story, from one end to the other", "universe"), ("The same story, from about 12 years", "mini"),
         ("How a sentence is understood", "sentences"), ("How it hears and speaks", "voice"), ("What it sends away", "house"),
         ("What Emkay is made of", "inside"), ("You make things in Blocks, and want to understand the code", "python"),
         ("The wrong skill answers", "question"), ("You've found a mistake, and want to correct it", "pull-request"),
         ("You've got a Mycroft Mark II, or a Raspberry Pi", "mark2")]


def shelf(books):
    """The front of it all: every book, side by side."""
    cards = "".join(f"""<article style="--a:{b.colours[0]};--b:{b.colours[1]};--on:{b.colours[2]};--thick:{1.2 + len(b.files) * .06:.1f}rem"><a class="stage" href="{b.slug}/index.html">{b.standing(b.slug + "/")}</a>
<p class="who">{b.who}</p><h2><a href="{b.slug}/index.html">{b.title}</a></h2><p class="lead">{b.short}</p>
<div class="go"><a class="first" href="{b.slug}/index.html">Open it</a><a href="{b.slug}/{b.pdf}">PDF</a></div><p class="small">Edition {b.edition} · {b.date}{" · a draft" if b.draft else ""}</p></article>""" for b in books)
    text = "Free books about OpenVoiceOS, the open voice assistant, with examples you can try in your browser while you read."
    title = {b.slug: b.title for b in books}
    start = "".join(f'<li>{why}: <a href="{slug}/index.html">{title[slug]}</a></li>' for why, slug in START if slug in title)
    old = [b for b in books if b.moved and b.moved["from"] == ""]
    # a PDF from before the move asks here if there is a newer one
    ask = "".join(f'<script>if(new URLSearchParams(location.search).has("have"))location.replace("{b.slug}/"+location.search)</script>' for b in old)
    (OUT / "index.html").write_text(document(SHELF, look("front"), f"""<main><div class="hello"><h1>{SHELF}</h1><p class="lead">{text}</p></div>
<div class="how start"><h2>Where do I start?</h2><p><b>Not here, if you're new.</b> Start with <a href="https://app.emkay.ai/">Emkay</a>, and talk to it. Come back when you'd like to know why it does what it does.</p>
<p>And you're not meant to read them all. Take the one that fits:</p>
<ul>{start}</ul></div>
<div class="shelf">{cards}</div>
<div class="how" id="made"><h2>How these books are made</h2>
<p>The ideas, who each book is for and the tone are mine. I've written the text together with Claude, an AI, which has written most of the words. The experiments have been run in a real Emkay. I've read every page, and we've corrected what I stumbled over.</p>
<p><b>That's why they say DRAFT.</b> The stamp doesn't come off until I've been through the whole book properly once more, and preferably somebody else has too. If you'd like to be that somebody, or you find a mistake, <a href="{REPO}/issues">tell me</a>.</p>
<p><b>No AI rewrites them while you sleep.</b> Pieces of code and version numbers are fetched from where they live. When code that the big guide leans on changes, the passage goes on a list, and a person reads it again. <a href="{REPO}#how-they-stay-true">See how it works</a>.</p>
<p>Andreas Lorensen</p></div>
<nav class="foot"><a href="https://books.emkay.ai/">books.emkay.ai</a><a href="{REPO}">The guides on GitHub</a><a href="https://openvoiceos.org/">OpenVoiceOS</a><a href="https://emkay.ai/">Emkay</a></nav></main>""",
        '<link rel="icon" href="icon.svg">' + ask + social(SHELF, text, URL, f"{URL}{books[0].slug}/images/cover.jpg")))
    shutil.copy(ROOT / "icon.svg", OUT)
    for b in old:
        b.old_addresses()


def main():
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    books = sorted((Book(f.parent) for f in (ROOT / "books").glob("*/book.toml")), key=lambda b: b.order)
    OUT.mkdir(exist_ok=True)
    mine = [b for b in books if not only or b.slug in only]
    for b in mine:
        b.site()
    if "--no-pdf" not in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            chrome = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
            for b in mine:
                b.print(chrome)
            chrome.close()
    shelf([b for b in books if not b.hidden])


if __name__ == "__main__":
    main()
