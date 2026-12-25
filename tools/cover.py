"""Draw a book's cover: python tools/cover.py <book> …     -> books/<book>/images/cover.jpg     (needs Chrome and playwright)

They are all the same sky: tonight's map from OVOS Atlas, where every dot is a real repo. What is different is in book.toml, under [cover]:
the lines of the title, what it says at the bottom, two colours, and motif.svg in the book's folder, drawn in the middle (0,0 is the middle, 1000 wide).
"""
import html, json, math, os, pathlib, random, sys, tomllib, urllib.request
from playwright.sync_api import sync_playwright

BOOKS = pathlib.Path(__file__).resolve().parent.parent / "books"
MAP = "https://emkay.ai/atlas/universe.json"
W, H, CX, CY, R = 1000, 1400, 500, 800, 520
FACE = ('<g fill="none" stroke-width="30" stroke-linecap="round"><circle cx="166" cy="210" r="56" stroke="#555"/><path d="M110 210a56 56 0 0 1 112 0" stroke="#fff"/>'
        '<circle cx="346" cy="210" r="56" stroke="#555"/><path d="M290 210a56 56 0 0 1 112 0" stroke="#fff"/><path d="M186 352q70 50 140 0" stroke="#fff"/></g>')


def draw(sky, book):
    c = tomllib.loads((book / "book.toml").read_text())["cover"]
    rnd, colors = random.Random(7), [f["color"] for f in sky["families"]]
    at = []
    for n in sky["nodes"]:
        dx, dy = n["x"] / 500 - 1, n["y"] / 500 - 1
        d, a = math.hypot(dx, dy) or .01, math.atan2(dy, dx)
        r = .36 + .72 * d
        at.append((CX + R * r * math.cos(a), CY + R * r * math.sin(a)))
    lines = "".join(f"M{at[a][0]:.0f} {at[a][1]:.0f}L{at[b][0]:.0f} {at[b][1]:.0f}" for a, b, *_ in rnd.sample(sky["edges"], 900))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.6 + math.sqrt(n.get("b", 0)) * .5:.1f}" fill="{colors[n["f"]]}"/>' for n, (x, y) in zip(sky["nodes"], at))
    far = "".join(f'<circle cx="{rnd.random() * W:.0f}" cy="{rnd.random() * H:.0f}" r="{rnd.random() * 1.3 + .3:.1f}" fill="#fff" opacity="{rnd.random() * .5 + .1:.2f}"/>' for _ in range(420))
    title, y = "", 118
    for text, size in c["title"]:
        y += size * .92
        title += f'<text x="{66 - size * .03:.0f}" y="{y:.0f}" font-size="{size}" font-weight="{800 if size > 70 else 500}" letter-spacing="{-size * .028:.1f}" fill="{"#fff" if size > 70 else c["light"]}">{html.escape(text)}</text>'
    foot = "".join(f'<text x="70" y="{1238 + 42 * i}" font-size="31">{html.escape(t)}</text>' for i, t in enumerate(c["says"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter,'Helvetica Neue',Arial,sans-serif">
<defs><radialGradient id="sky" cx=".5" cy=".57" r=".8"><stop offset="0" stop-color="{c["sky"]}"/><stop offset=".48" stop-color="{c["deep"]}"/><stop offset="1" stop-color="#050914"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="{c["light"]}" stop-opacity=".5"/><stop offset="1" stop-color="{c["light"]}" stop-opacity="0"/></radialGradient>
<linearGradient id="top" x2="0" y2="1"><stop offset="0" stop-color="#050914" stop-opacity=".9"/><stop offset=".78" stop-color="#050914" stop-opacity=".66"/><stop offset="1" stop-color="#050914" stop-opacity="0"/></linearGradient>
<linearGradient id="low" x2="0" y2="1"><stop offset="0" stop-color="#050914" stop-opacity="0"/><stop offset=".55" stop-color="#050914" stop-opacity=".9"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>{far}<path d="{lines}" stroke="{c["light"]}" stroke-width=".7" opacity=".13" fill="none"/><g opacity=".75">{dots}</g>
<circle cx="{CX}" cy="{CY}" r="430" fill="url(#glow)"/><rect width="{W}" height="{y + 90:.0f}" fill="url(#top)"/><rect y="1090" width="{W}" height="310" fill="url(#low)"/>
<g transform="translate({CX} {CY})">{(book / "motif.svg").read_text()}</g>{title}
<g transform="translate(752 1010) rotate(8 95 95)"><rect x="-4" y="-4" width="198" height="198" rx="40" fill="{c["light"]}" opacity=".6"/><rect width="190" height="190" rx="36" fill="#000"/><g transform="scale(.371)">{FACE}</g></g>
<g fill="#dfeaf6">{foot}<text x="70" y="1348" font-size="36" font-weight="700" fill="#fff">Andreas Lorensen</text><text x="930" y="1348" text-anchor="end" font-size="25" fill="{c["light"]}">{html.escape(c["who"])}</text></g></svg>'''


def main():
    with urllib.request.urlopen(MAP) as f:
        sky = json.load(f)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        page = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        for name in sys.argv[1:]:
            page.set_content(f'<body style="margin:0">{draw(sky, BOOKS / name)}')
            (BOOKS / name / "images").mkdir(exist_ok=True)
            page.screenshot(path=str(BOOKS / name / "images/cover.jpg"), type="jpeg", quality=86)
            print(name)
        b.close()


if __name__ == "__main__":
    main()
