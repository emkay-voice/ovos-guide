"""Make the book as web pages: python tools/pages.py  ->  site/   (pip install markdown)
The PDF is made from the same chapters by tools/pdf.py, and the front page links to it."""
import datetime, html, json, pathlib, re, shutil, subprocess, tomllib
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
TITLE = "A Guide to the OVOS Universe"
BOOK = tomllib.loads((ROOT / "sources.toml").read_text())["book"]
DRAFT = BOOK["draft"]


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout.strip()


# 0.2.7: the edition a person sets in sources.toml, and how many times the book has changed since the start.
# (It needs the whole history: fetch-depth 0 in the workflow.)
CONTENT = ("chapters", "examples", "scripts", "images", "CHANGES.md")
EDITION = f'{BOOK["edition"]}.{git("rev-list", "--count", "HEAD", "--", *CONTENT) or "0"}'
_day = datetime.date.fromisoformat(git("log", "-1", "--format=%cs", "--", *CONTENT) or str(datetime.date.today()))
DATE = f"{_day.day} {_day:%B %Y}"
REPO = "https://github.com/emkay-voice/ovos-guide"
URL = "https://emkay.ai/ovos-guide/"
PARTS = {"00": "", "01": "How it works", "05": "Your first skills", "11": "Beyond skills", "18": "The whole thing", "99": ""}
CSS = """
:root{--bg:#fbfaf7;--ink:#1c2430;--dim:#5b6675;--line:#dcdad2;--box:#eef5fb;--link:#0b67a8}
@media(prefers-color-scheme:dark){:root{--bg:#0f1319;--ink:#dfe4ea;--dim:#98a3b0;--line:#2a323d;--box:#16212c;--link:#6db9f0}}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.62 Georgia,'Times New Roman',serif}
main{max-width:44rem;margin:0 auto;padding:1.5rem 1.1rem 4rem}
h1,h2,h3,nav,.part,table{font-family:system-ui,-apple-system,'Segoe UI',sans-serif}
h1{font-size:2.1rem;line-height:1.15;margin:1.2rem 0 1.4rem}h2{font-size:1.35rem;margin:2.6rem 0 .6rem}h3{font-size:1.08rem;margin:1.8rem 0 .4rem}
a{color:var(--link)}code{font:.86em ui-monospace,Consolas,Menlo,monospace;overflow-wrap:anywhere}
pre{background:#0d1117;color:#e6edf3;padding:.85rem 1rem;border-radius:8px;overflow:auto;line-height:1.45}
pre code{white-space:pre-wrap;font-size:.8rem}
img{max-width:100%;height:auto;border-radius:8px}
blockquote{margin:1.4rem 0;padding:.15rem 1.1rem;border-left:4px solid var(--link);background:var(--box)}
.scroll{overflow-x:auto}table{border-collapse:collapse;font-size:.92rem}td,th{padding:.4rem .9rem .4rem 0;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
nav{display:flex;justify-content:space-between;gap:1rem;font-size:.92rem;padding:.4rem 0}nav.foot{border-top:1px solid var(--line);margin-top:3rem;padding-top:1rem}
.part{font-size:1.05rem;font-weight:600;margin:2rem 0 .3rem}ol.toc{list-style:none;padding:0;margin:0}ol.toc li{padding:.28rem 0}
a.pic,a.wide{display:block}@media(min-width:1100px){a.wide{width:66rem;margin-left:calc(50% - 33rem)}}
.lookup{margin:3rem 0 1rem;padding:1.1rem 1.2rem 1.3rem;border:1px solid var(--line);border-radius:14px;background:var(--box)}
.lookup h2{display:flex;align-items:center;gap:.55rem;margin:0 0 .8rem;font-size:1.15rem}.lookup h2 svg{width:1.5rem;color:var(--link)}
.lookup div{display:grid;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:.5rem}
.lookup a{display:flex;align-items:center;gap:.7rem;padding:.55rem .75rem;border-radius:9px;background:var(--bg);border:1px solid var(--line);text-decoration:none;color:var(--ink);font:500 .95rem/1.25 system-ui,-apple-system,'Segoe UI',sans-serif}
.lookup a:hover{border-color:var(--link)}.lookup a svg{width:1.55rem;flex:none;color:var(--link)}.lookup small{display:block;color:var(--dim);font-weight:400;font-size:.78rem}
.ed{color:var(--dim);font:.82rem system-ui,sans-serif;margin-left:auto;align-self:center;text-decoration:none}nav .draft{margin-left:.7rem}
.newer{background:#0d7fc0;color:#fff;padding:.6rem 1rem;border-radius:10px;font:500 .95rem system-ui,sans-serif;margin:0 0 1rem}.newer a{color:#fff}
.lead{color:var(--dim);font-size:1.15rem}
.draft{color:#d3202a;border:2px solid #d3202a;border-radius:5px;padding:0 .45rem;font-weight:800;letter-spacing:.08em;font-size:.8rem;text-decoration:none;align-self:center}
.note{border-left:4px solid #d3202a;padding:.1rem 1.1rem;margin:1.6rem 0}
"""


ED = f'<a class="ed" href="whats-new.html" title="What is new in it">Edition {EDITION} · {DATE}</a>'
MARK = ED + '<a class="draft" href="index.html">DRAFT</a>' if DRAFT else ED
STAMP = '<div class="stamp">DRAFT</div>' if DRAFT else ""
NOTE = ('<div class="note"><p><b>This is a draft.</b> It is all here and you can read it, but it has mistakes in it that nobody has found '
        f'yet. If you find one, please <a href="{REPO}/issues">tell me</a>.</p></div>') if DRAFT else ""


CHECK = """<script>(async()=>{const mine=%s,have=new URLSearchParams(location.search).get("have");try{
const now=await(await fetch("version.json",{cache:"no-store"})).json(),box=document.createElement("p");box.className="newer";
if(have&&have!==now.edition)box.innerHTML="You have edition "+have.replace(/[^\\w.]/g,"")+". The newest is <b>"+now.edition+"</b>, from "+now.date+". <a href='ovos-guide.pdf'>Get the new PDF</a> or see <a href='whats-new.html'>what is new</a>.";
else if(have)box.textContent="You have the newest edition, "+now.edition+".";
else if(now.edition!==mine)box.innerHTML="A newer edition of this page is out: "+now.edition+". <a href=''>Load it</a>";else return;
document.querySelector("main").prepend(box)}catch(e){}})()</script>""" % json.dumps(EDITION)


def page(title, body):
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>{html.escape(title)}</title><link rel='icon' href='images/icon.svg'><style>{CSS}</style></head><body><main>{body}</main>{CHECK}</body></html>\n")


FRONT = """
body{background:radial-gradient(120% 90% at 28% 30%,#22406b,#0c1629 55%,#050914);color:#e8eef6;min-height:100vh}
main{max-width:68rem;padding:2.5rem 1.4rem 3rem}a{color:#7cc8ff}
.hero{display:grid;grid-template-columns:minmax(0,25rem) minmax(0,1fr);gap:3.5rem;align-items:center}
.stage{perspective:1700px;padding:1.5rem 1rem 3.2rem 1.6rem}
.book{position:relative;aspect-ratio:5/7;transform-style:preserve-3d;transform:rotateX(5deg) rotateY(-27deg) rotateZ(1deg);--t:3.1rem;transition:transform .7s}
.stage:hover .book{transform:rotateX(3deg) rotateY(-12deg)}
.face{position:absolute;inset:0;border-radius:3px 7px 7px 3px;overflow:hidden;transform:translateZ(calc(var(--t)/2));background:#0c1629}
.face img{width:100%;height:100%;border-radius:0;display:block}
.face:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.45),rgba(255,255,255,.2) 2.2%,rgba(0,0,0,.32) 4.2%,transparent 8%,transparent 62%,rgba(255,255,255,.12) 82%,transparent)}
.pages{position:absolute;top:.6%;bottom:.6%;right:0;width:var(--t);transform:translateX(50%) rotateY(90deg) translateZ(-.35rem);background:repeating-linear-gradient(90deg,#f6f1e4 0 1px,#d5cdb9 1px 3px)}
.back{position:absolute;inset:0;border-radius:3px 7px 7px 3px;background:#070d1a;transform:translateZ(calc(var(--t)/-2));box-shadow:3.2rem 3.4rem 4rem rgba(0,0,0,.62)}
.stamp{position:absolute;left:50%;top:51%;transform:translate(-50%,-50%) rotate(-24deg);border:.045em solid;outline:.018em solid;outline-offset:.035em;border-radius:.09em;color:#e3202c;font:900 clamp(3.6rem,15vw,5.6rem)/1 'Arial Black',Impact,system-ui,sans-serif;letter-spacing:.07em;padding:.1em .08em .1em .15em;opacity:.9;z-index:1}
.hero h1{font-size:clamp(2.3rem,5vw,3.4rem);line-height:1.05;margin:0 0 1rem}.lead{color:#b9c9dc;font-size:1.22rem}
.go{display:flex;flex-wrap:wrap;gap:.8rem;margin:1.8rem 0 1rem}.go a{font:600 1.05rem system-ui,sans-serif;padding:.8rem 1.35rem;border-radius:999px;text-decoration:none;border:2px solid #22a7f0;color:#fff}.go a.first{background:#0d7fc0;border-color:#0d7fc0}
.small{font-size:.92rem;color:#9fb1c6}.note{background:rgba(211,32,42,.13)}
.toc-all{columns:2;column-gap:3.5rem;margin-top:3rem;border-top:1px solid #2b3d58;padding-top:1rem}.toc-all .part,.toc-all li{break-inside:avoid}.toc-all .part{break-after:avoid}.toc-all br{display:none}.toc-all a{text-decoration:none}.toc-all a:hover{text-decoration:underline}
nav.foot{border-color:#2b3d58}
@media(max-width:800px){.hero{grid-template-columns:1fr;gap:1rem}.stage{width:min(100%,19rem);box-sizing:border-box;margin:0 auto;padding-right:2.6rem}.toc-all{columns:1}main{padding-top:1rem}.stamp{font-size:4.1rem}}
"""


def front(first, toc):
    lead = "How an open voice assistant works, why it is built that way, and how to make something with it. For nerds and half-nerds."
    body = f"""<div class="hero"><div class="stage"><div class="book"><div class="back"></div><div class="pages"></div>
<div class="face"><img src="images/cover.jpg" alt="The cover: a map of every repo in the OVOS universe, with the OVOS egg in the middle and Emkay in orbit around it">{STAMP}</div></div></div>
<div><h1>{TITLE}</h1><p class="lead">{lead}</p>
<div class="go"><a class="first" href="{first}.html">Read it online</a><a href="ovos-guide.pdf">Download the PDF</a></div>
<p class="small"><b>Edition {EDITION}</b>, {DATE} · <a href="whats-new.html">What is new</a></p>
<p class="small">Twelve years old, or teaching somebody who is? There is <a href="mini/index.html">a book for the mini-nerds</a>.</p>
<p class="small">Free, and open source. The book on the picture isn't printed. Yet.</p>{NOTE}</div></div>
<div class="toc-all">{toc}</div>
<nav class="foot"><a href="{REPO}">The book on GitHub</a><a href="https://openvoiceos.org/">OpenVoiceOS</a><a href="https://emkay.ai/">Emkay</a></nav>"""
    social = (f'<meta name="description" content="{lead}"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{lead}">'
              f'<meta property="og:image" content="{URL}images/cover.jpg"><meta property="og:url" content="{URL}">')
    return page(TITLE, body).replace("</style>", FRONT + "</style>" + social, 1)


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


def render(text):
    text = re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)
    text = re.sub(r"\]\((\d\d-[\w-]+)\.md\)", r"](\1.html)", text).replace("](../images/", "](images/")
    out = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    out = re.sub(r"<code>[^<]*</code>", lambda m: m[0].replace("\\|", "|"), out)     # GitHub wants \\| in a table
    out = re.sub(r'<img alt="([^"]*)" src="(images/[^"]+)" ?/?>', lambda m: f'<a class="{"wide" if "code-debug" in m[2] or "code-tests" in m[2] else "pic"}" href="{m[2]}">{m[0]}</a>', out)     # a click shows it in full
    out = re.sub(r"<h2>Look it up</h2>\s*<p>(.*?)</p>", look_up, out, flags=re.S)
    return out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "images").mkdir(parents=True)
    files = sorted((ROOT / "chapters").glob("*.md"))
    titles = [f.read_text().split("\n", 1)[0].lstrip("# ") for f in files]
    used = set()
    toc = ""
    for i, f in enumerate(files):
        text = f.read_text()
        used |= set(re.findall(r"\.\./images/([\w-]+\.png)", text))
        part = PARTS.get(f.stem[:2])
        if part is not None:
            toc += ("</ol>" if toc else "") + (f'<p class="part">{part}</p>' if part else "<br>") + '<ol class="toc">'
        toc += f'<li><a href="{f.stem}.html">{html.escape(titles[i])}</a></li>'
        prev = f'<a href="{files[i-1].stem}.html">← {html.escape(titles[i-1])}</a>' if i else "<span></span>"
        nxt = f'<a href="{files[i+1].stem}.html">{html.escape(titles[i+1])} →</a>' if i + 1 < len(files) else "<span></span>"
        (OUT / f"{f.stem}.html").write_text(page(f"{titles[i]} – {TITLE}",
            f'<nav><a href="index.html">{TITLE}</a>{MARK}</nav>{render(text)}<nav class="foot">{prev}{nxt}</nav>'))
    for name in used | {"cover.jpg"}:
        shutil.copy(ROOT / "images" / name, OUT / "images")
    shutil.copy(ROOT / "icon.svg", OUT / "images")
    (OUT / "whats-new.html").write_text(page(f"What is new – {TITLE}", f'<nav><a href="index.html">{TITLE}</a>{MARK}</nav>' + render((ROOT / "CHANGES.md").read_text())))
    (OUT / "version.json").write_text(json.dumps({"edition": EDITION, "date": DATE, "draft": DRAFT}) + "\n")
    (OUT / "index.html").write_text(front(files[0].stem, toc + "</ol>"))
    print(len(files), "pages in", OUT, "– edition", EDITION, DATE)


if __name__ == "__main__":
    main()
