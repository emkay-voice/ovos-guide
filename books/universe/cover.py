"""Draw the cover: tonight's map from OVOS Atlas, with the OVOS egg in the middle and Emkay in orbit.

  python books/universe/cover.py      -> images/cover.jpg     (needs Chrome and `pip install playwright`)

Every dot is a real repo and every line two that talk to each other, so a new cover is a new sky.
"""
import base64, json, math, os, pathlib, random, urllib.request
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
MAP = "https://emkay.ai/atlas/universe.json"
W, H, CX, CY, R = 1000, 1400, 500, 800, 520


def draw(sky):
    rnd = random.Random(7)
    nodes, colors = sky["nodes"], [f["color"] for f in sky["families"]]
    at = []
    for n in nodes:
        dx, dy = n["x"] / 500 - 1, n["y"] / 500 - 1
        d, a = math.hypot(dx, dy) or .01, math.atan2(dy, dx)
        r = .36 + .72 * d                       # room for the egg
        at.append((CX + R * r * math.cos(a), CY + R * r * math.sin(a)))
    lines = "".join(f"M{at[a][0]:.0f} {at[a][1]:.0f}L{at[b][0]:.0f} {at[b][1]:.0f}" for a, b, *_ in rnd.sample(sky["edges"], 1100))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.8 + math.sqrt(n.get("b", 0)) * .62:.1f}" fill="{colors[n["f"]]}"/>'
                   for n, (x, y) in zip(nodes, at))
    far = "".join(f'<circle cx="{rnd.random() * W:.0f}" cy="{rnd.random() * H:.0f}" r="{rnd.random() * 1.3 + .3:.1f}" fill="#fff" opacity="{rnd.random() * .5 + .1:.2f}"/>' for _ in range(420))
    egg = base64.b64encode((ROOT / "images/ovos-egg.png").read_bytes()).decode()
    face = ('<g fill="none" stroke-width="30" stroke-linecap="round"><circle cx="166" cy="210" r="56" stroke="#555"/><path d="M110 210a56 56 0 0 1 112 0" stroke="#fff"/>'
            '<circle cx="346" cy="210" r="56" stroke="#555"/><path d="M290 210a56 56 0 0 1 112 0" stroke="#fff"/><path d="M186 352q70 50 140 0" stroke="#fff"/></g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter,'Helvetica Neue',Arial,sans-serif">
<defs><radialGradient id="sky" cx=".5" cy=".57" r=".8"><stop offset="0" stop-color="#1d3a63"/><stop offset=".45" stop-color="#0d1a33"/><stop offset="1" stop-color="#050914"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#fff"/><stop offset=".62" stop-color="#f4f8ff"/><stop offset=".72" stop-color="#cfe6ff" stop-opacity=".55"/><stop offset="1" stop-color="#22a7f0" stop-opacity="0"/></radialGradient>
<linearGradient id="top" x2="0" y2="1"><stop offset="0" stop-color="#050914" stop-opacity=".92"/><stop offset=".75" stop-color="#050914" stop-opacity=".72"/><stop offset="1" stop-color="#050914" stop-opacity="0"/></linearGradient>
<linearGradient id="low" x2="0" y2="1"><stop offset="0" stop-color="#050914" stop-opacity="0"/><stop offset=".55" stop-color="#050914" stop-opacity=".9"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>{far}
<path d="{lines}" stroke="#7fc4ff" stroke-width=".7" opacity=".17" fill="none"/>{dots}
<circle cx="{CX}" cy="{CY}" r="438" fill="none" stroke="#3ecf8e" stroke-width="3" stroke-dasharray="2 13" stroke-linecap="round" opacity=".75"/>
<circle cx="{CX}" cy="{CY}" r="262" fill="url(#glow)"/><image href="data:image/png;base64,{egg}" x="{CX - 150}" y="{CY - 150}" width="300" height="300"/>
<rect width="{W}" height="440" fill="url(#top)"/><rect y="1090" width="{W}" height="310" fill="url(#low)"/>
<g fill="#fff"><text x="70" y="132" font-size="52" font-weight="500" fill="#bfe3ff">A Guide to the</text>
<text x="62" y="262" font-size="150" font-weight="800" letter-spacing="-4">OVOS</text><text x="64" y="382" font-size="128" font-weight="800" letter-spacing="-4">Universe</text></g>
<g transform="translate(722 990) rotate(8 106 106)"><rect x="-4" y="-4" width="220" height="220" rx="44" fill="#22a7f0" opacity=".55"/><rect width="212" height="212" rx="40" fill="#000"/><g transform="scale(.414)">{face}</g></g>
<g fill="#dfeaf6"><text x="70" y="1238" font-size="31">How an open voice assistant works, why it is built</text><text x="70" y="1280" font-size="31">that way, and how to make something with it</text>
<text x="70" y="1348" font-size="36" font-weight="700" fill="#fff">Andreas Lorensen</text><text x="930" y="1348" text-anchor="end" font-size="25" fill="#9fb4cb">for nerds and half-nerds</text></g></svg>'''


def main():
    with urllib.request.urlopen(MAP) as f:
        svg = draw(json.load(f))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"))
        page = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1.5)
        page.set_content(f'<body style="margin:0">{svg}')
        page.screenshot(path=str(ROOT / "images/cover.jpg"), type="jpeg", quality=86)
        b.close()


if __name__ == "__main__":
    main()
