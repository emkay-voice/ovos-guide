"""The other books: every folder in books/ with a book.toml becomes site/<folder>/ - a front page, a page for each
chapter and a PDF.   python tools/books.py [--no-pdf]     (after tools/pages.py; the PDF needs Chrome and playwright)

A chapter is Markdown with boxes in it:

    :::try            :::word skill        :::break  :::hood  :::mission  :::warn  :::teacher
    text              text
    :::               :::
"""
import datetime, html, json, os, pathlib, re, shutil, sys, tomllib
import markdown

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pages import OUT, REPO, ROOT, URL, git

LOOK = (ROOT / "books/look.css").read_text()
BOX = {"try": ("▶", "Try it"), "word": ("🤓", "Nerd word"), "break": ("🔨", "Break it on purpose"), "hood": ("🔧", "Under the hood"),
       "mission": ("🚀", "Missions"), "warn": ("✋", "Good to know"), "teacher": ("🎓", "A teacher to talk to")}
CHECK = """<script>(async()=>{const mine=%s,have=new URLSearchParams(location.search).get("have");try{
const now=await(await fetch("version.json",{cache:"no-store"})).json(),box=document.createElement("p");box.className="newer";
if(have&&have!==now.edition)box.innerHTML="You have edition "+have.replace(/[^\\w.]/g,"")+". The newest is <b>"+now.edition+"</b>. <a href='%s'>Get the new PDF</a>.";
else if(have)box.textContent="You have the newest edition, "+now.edition+".";
else if(now.edition!==mine)box.innerHTML="There is a newer edition of this page. <a href=''>Load it</a>";else return;
document.querySelector("main,.front").prepend(box)}catch(e){}})()</script>"""
PRINT = """@page{size:176mm 250mm;margin:17mm 16mm 19mm}@page cover{margin:0}
body{background:#fff;font-size:11.5pt;line-height:1.5}main{max-width:none;padding:0}section{break-before:page}section+section header{margin-top:0}
header{margin:0 0 7mm;padding:8mm 7mm;border-radius:6mm}header b{font-size:20pt;width:17mm;height:17mm;border-radius:4mm}h1{font-size:25pt}h2{font-size:16pt;margin:8mm 0 2mm}h1,h2,h3{break-after:avoid}
section>ul:has(+p:last-child),section>p:last-child{break-before:avoid}
img{max-height:95mm;max-width:min(100%,105mm);margin:4mm auto;break-inside:avoid;border-width:.5mm}img.full{max-width:100%}pre,tr,blockquote{break-inside:avoid}pre code{font-size:8.8pt}p{orphans:2;widows:2}
.box{margin:6mm 0;padding:1mm 5mm 2mm;border-width:.6mm;border-radius:4mm;break-inside:avoid}.box.long{break-inside:auto}.box h3{font-size:12.5pt}table{font-size:9.8pt;width:100%}.scroll{overflow:visible}
.cover{page:cover;position:relative;width:176mm;height:249.5mm;overflow:hidden}.cover img{width:100%;height:100%;max-width:none;max-height:none;object-fit:cover;border:0;border-radius:0;margin:0}.stamp{font-size:34mm}
.in{list-style:none;padding:0}.in a{display:flex;gap:4mm;text-decoration:none;color:#221d3a;font-weight:700}.in b{min-width:9mm;color:#6d4bd0}"""
md = lambda t: markdown.markdown(t, extensions=["fenced_code", "sane_lists", "tables"])


def box(m):
    kind, extra = m[1], m[2].strip()
    icon, name = BOX[kind]
    name = extra if kind == "break" and extra else name + (f": <em>{extra}</em>" if extra else "")
    long = " long" if len(m[3]) > 900 else ""
    return f'\n<div class="box {kind}{long}"><h3><span>{icon}</span>{name}</h3>{md(m[3])}</div>\n'


class Book:
    def __init__(self, folder):
        self.dir, self.slug = folder, folder.name
        self.__dict__.update(tomllib.loads((folder / "book.toml").read_text()))
        parts = [f"books/{self.slug}/{p}" for p in ("chapters", "examples", "scripts", "images")]
        self.edition = f'{self.edition}.{git("rev-list", "--count", "HEAD", "--", *parts) or "0"}'
        day = datetime.date.fromisoformat(git("log", "-1", "--format=%cs", "--", *parts) or str(datetime.date.today()))
        self.date = f"{day.day} {day:%B %Y}"
        self.out, self.url, self.pdf = OUT / self.slug, f"{URL}{self.slug}/", f"{self.slug}-guide.pdf"
        self.files = sorted((folder / "chapters").glob("*.md"))
        self.stamp = '<div class="stamp">DRAFT</div>' if self.draft else ""
        self.heads = {}
        for f in self.files:
            m = re.match(r"# (?:(\d+)\. )?(.*)", f.read_text())
            self.heads[f.stem] = (m[1] or "🎒", m[2])

    def render(self, f):
        body = re.sub(r"^:::(\w+)(.*?)\n(.*?)\n:::$", box, f.read_text().replace("](../images/", "](images/"), flags=re.S | re.M)
        out = md(re.sub(r"\]\((\d\d-[\w-]+)\.md\)", r"](\1.html)", body))
        out = out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
        out = re.sub(r'<img alt="([^"]*)" src="(images/[^"]+)" title="full" ?/?>', r'<img class="full" alt="\1" src="\2">', out)
        n, title = self.heads[f.stem]
        return re.sub(r"<h1>.*?</h1>", lambda _: f"<header><b>{n}</b><h1>{title}</h1></header>", out, count=1)

    def page(self, title, body, extra=""):
        return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                f'<title>{html.escape(title)}</title><link rel="icon" href="../images/icon.svg">{extra}<style>{LOOK}</style></head><body>{body}'
                f'{CHECK % (json.dumps(self.edition), self.pdf)}</body></html>\n')

    def toc(self, link):
        return "".join(f'<li><a href="{link(s)}"><b>{n}</b>{t}</a></li>' for s, (n, t) in self.heads.items())

    def site(self):
        shutil.rmtree(self.out, ignore_errors=True)
        (self.out / "images").mkdir(parents=True)
        for pic in {"cover.jpg"} | set(re.findall(r"\]\(\.\./images/([\w.-]+)", "".join(f.read_text() for f in self.files))):
            shutil.copy(self.dir / "images" / pic, self.out / "images")
        ed = f'<span class="ed">Edition {self.edition}{" · DRAFT" if self.draft else ""}</span>'
        s = [f.stem for f in self.files]
        for i, f in enumerate(self.files):
            go = lambda k, a, b: f'<a href="{s[k]}.html">{a}{self.heads[s[k]][1]}{b}</a>'
            foot = (go(i - 1, "← ", "") if i else "<span></span>") + (go(i + 1, "", " →") if i + 1 < len(s) else "<span></span>")
            grown = ' class="grown"' if f.stem in self.grown else ""
            (self.out / f"{f.stem}.html").write_text(self.page(f"{self.heads[f.stem][1]} – {self.title}",
                f'<nav class="top"><a href="index.html">{self.title}</a>{ed}</nav><main{grown}>{self.render(f)}<nav class="foot">{foot}</nav></main>'))
        note = (f'<p class="note"><b>This is a draft.</b> Somebody your age has to try it first! If something is wrong, or too hard, or boring, '
                f'please <a href="{REPO}/issues">tell me</a>.</p>') if self.draft else ""
        social = (f'<meta name="description" content="{self.lead}"><meta property="og:title" content="{self.title}"><meta property="og:description" content="{self.lead}">'
                  f'<meta property="og:image" content="{self.url}images/cover.jpg"><meta property="og:url" content="{self.url}">')
        (self.out / "index.html").write_text(self.page(self.title, f"""<div class="front"><div class="pic"><img src="images/cover.jpg" alt="The cover">{self.stamp}</div><div><h1>{self.title}</h1>
<p class="sub">{self.subtitle}</p><p class="promise">{self.promise}</p><p>{self.lead}</p><p class="go"><a class="first" href="{s[0]}.html">Start here</a><a href="{self.pdf}">Get the PDF</a></p>
<p class="small">Edition {self.edition}, {self.date}. Free, and open source.</p>{note}</div></div><main><ol class="toc">{self.toc(lambda x: x + ".html")}</ol>
<nav class="foot"><a href="../index.html">The big book, for nerds and half-nerds</a><a href="{REPO}/tree/main/books/{self.slug}">This book on GitHub</a></nav></main>""", social))
        (self.out / "version.json").write_text(json.dumps({"edition": self.edition, "date": self.date, "draft": self.draft}) + "\n")
        print(len(s), "pages in", self.out, "– edition", self.edition)

    def print(self, chrome):
        body = ""
        for f in self.files:
            text = re.sub(r'href="(\d\d-[\w-]+)\.html"', r'href="#\1"', self.render(f))
            body += f'<section id="{f.stem}"{" class=grown" if f.stem in self.grown else ""}>{text}</section>'
        src = self.out / "_book.html"
        src.write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{self.title}</title><style>{LOOK}{PRINT}</style></head><body>'
                       f'<div class="cover"><img src="images/cover.jpg" alt="">{self.stamp}</div><main><h1>{self.title}</h1><p>{self.promise}</p>'
                       f'<p>Edition {self.edition}, {self.date}{" – a draft" if self.draft else ""}. <a href="{self.url}?have={self.edition}">Is there a newer one?</a> It is free, and it lives at <a href="{self.url}">{self.url.split("//")[1]}</a>.</p>'
                       f'<ol class="in">{self.toc(lambda x: "#" + x)}</ol>{body}</main></body></html>')
        foot = (f'<div style="font:8px Nunito,Inter,Arial,sans-serif;width:100%;padding:0 16mm;display:flex;justify-content:space-between;color:#6a5f95">'
                f'<span>{self.title} · edition {self.edition}{" · DRAFT" if self.draft else ""}</span><span class="pageNumber"></span></div>')
        pg = chrome.new_page()
        pg.goto(src.as_uri())
        pg.evaluate("document.fonts.ready.then(() => 1)")
        pg.pdf(path=str(self.out / self.pdf), prefer_css_page_size=True, print_background=True, outline=True, tagged=True,
               display_header_footer=True, header_template="<span></span>", footer_template=foot)
        src.unlink()
        print(self.pdf, (self.out / self.pdf).stat().st_size // 1024, "KB")


def main():
    books = [Book(f.parent) for f in sorted((ROOT / "books").glob("*/book.toml"))]
    for b in books:
        b.site()
    if "--no-pdf" not in sys.argv:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            chrome = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
            for b in books:
                b.print(chrome)
            chrome.close()


if __name__ == "__main__":
    main()
