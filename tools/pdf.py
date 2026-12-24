"""Make the whole book as one PDF, with the cover: python tools/pdf.py  ->  site/ovos-guide.pdf
Needs Chrome and `pip install markdown playwright`. Run it after tools/pages.py."""
import html, os, pathlib, re, sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from pages import CSS, DATE, DRAFT, EDITION, OUT, PARTS, ROOT, TITLE, URL, render

PRINT = """
@page{size:176mm 250mm;margin:19mm 17mm 20mm}@page cover{margin:0}
body{background:#fff;color:#111;font-size:11pt;line-height:1.5}main{max-width:none;padding:0}
a{color:#0b5f95}h1{font-size:23pt;margin:0 0 8mm}h2{font-size:14.5pt;margin:8mm 0 2mm}h3{font-size:12pt}h1,h2,h3{break-after:avoid}
section{break-before:page}pre{background:#f3f5f8;color:#14202e;border:1px solid #d5dce5;padding:2.6mm 3.4mm}pre code{font-size:8.6pt;overflow-wrap:anywhere}
pre,blockquote,img,tr{break-inside:avoid}pre.long{break-inside:auto}p{orphans:2;widows:2}img{max-height:170mm;display:block;margin:0 auto}
table{font-size:9.6pt;width:100%}.scroll{overflow:visible}blockquote{background:#eef5fb;border-color:#0b67a8}
.cover{page:cover;position:relative;width:176mm;height:249.5mm;overflow:hidden;background:#050914}.cover img{width:100%;height:100%;max-height:none;object-fit:cover;border-radius:0}
.stamp{position:absolute;left:50%;top:53%;transform:translate(-50%,-50%) rotate(-24deg);border:2.2mm solid;border-radius:4mm;color:#e3202c;font:900 34mm/1 'Arial Black',Impact,Inter,sans-serif;letter-spacing:.06em;padding:2mm 2mm 2mm 4mm;opacity:.88}
.contents{columns:2;column-gap:10mm;margin-top:8mm}.contents .part{break-after:avoid}
a.wide{width:auto!important;margin:0!important}.lookup{break-inside:avoid;padding:4mm 5mm;margin-top:9mm}.lookup h2{font-size:12.5pt;margin:0 0 3mm}.lookup div{grid-template-columns:1fr 1fr;gap:2mm}.lookup a{font-size:9.4pt;padding:1.6mm 2.4mm}.lookup small{font-size:7.6pt}
.part{font-size:12.5pt;margin:5mm 0 1mm}ol.toc li{padding:.6mm 0}ol.toc a{text-decoration:none}
"""


def main():
    files = sorted((ROOT / "chapters").glob("*.md"))
    toc, body = "", ""
    for f in files:
        title = html.escape(f.read_text().split("\n", 1)[0].lstrip("# "))
        if PARTS.get(f.stem[:2]) is not None:
            toc += ("</ol>" if toc else "") + f'<p class="part">{PARTS[f.stem[:2]]}</p><ol class="toc">'
        toc += f'<li><a href="#{f.stem}">{title}</a></li>'
        text = re.sub(r'href="(\d\d-[\w-]+)\.html(?:#[^"]*)?"', r'href="#\1"', render(f.read_text()))
        text = re.sub(r'<a class="(?:pic|wide)" href="images/[^"]+">(.*?)</a>', r'\1', text)
        text = re.sub(r"<pre>(.*?)</pre>", lambda m: ('<pre class="long">' if m[1].count("\n") > 24 else "<pre>") + m[1] + "</pre>", text, flags=re.S)
        body += f'<section id="{f.stem}">{text}</section>'
    stamp = '<div class="stamp">DRAFT</div>' if DRAFT else ""
    note = "<p><b>This is a draft.</b> It has mistakes in it that nobody has found yet.</p>" if DRAFT else ""
    page = (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{TITLE}</title><style>{CSS}{PRINT}</style></head><body>'
            f'<div class="cover"><img src="images/cover.jpg" alt="">{stamp}</div><main><h1>{TITLE}</h1>{note}<p><b>Edition {EDITION}</b>, {DATE}. The book changes when OVOS does. <a href="{URL}?have={EDITION}">Is there a newer one?</a> It is always at <a href="{URL}">{URL.split("//")[1]}</a>.</p><div class="contents">{toc}</ol></div>{body}</main></body></html>')
    src = OUT / "_book.html"
    src.write_text(page)
    foot = (f'<div style="font:8px Inter,Arial,sans-serif;width:100%;padding:0 17mm;display:flex;justify-content:space-between;color:#667">'
            f'<span>{TITLE} · edition {EDITION}, {DATE}{" · DRAFT" if DRAFT else ""}</span><span class="pageNumber"></span></div>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        pg = b.new_page()
        pg.goto(src.as_uri())
        pg.pdf(path=str(OUT / "ovos-guide.pdf"), prefer_css_page_size=True, print_background=True, outline=True, tagged=True,
               display_header_footer=True, header_template="<span></span>", footer_template=foot)
        b.close()
    src.unlink()
    print("ovos-guide.pdf", (OUT / "ovos-guide.pdf").stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
