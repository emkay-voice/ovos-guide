"""Make the book's profile: one link starts an Emkay with the terminal open and
every chapter's experiments in ~/scripts.

  python tools/profile.py          writes profile/ovos-guide.json
  python tools/profile.py --link   and prints a link with the whole profile in it

A script from scripts/*.sh goes in as it is. `#files <folder>` in one becomes the
lines that write that folder's files, so the reader's skill is the tested one.
"""
import base64, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def quoted(line):
    return '"' + line.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`") + '"'


def files(folder):
    base = ROOT / folder
    out, made = [], set()
    for f in sorted(base.rglob("*")):
        rel = f.relative_to(base.parent)
        if not f.is_file() or "tests" in rel.parts or "test" in rel.parts or "__pycache__" in rel.parts or ".egg-info" in str(rel) or any(p.startswith(".") for p in rel.parts):
            continue
        if str(rel.parent) not in made:
            made.add(str(rel.parent))
            out.append(f"mkdir -p {rel.parent}")
        for n, line in enumerate(f.read_text().rstrip("\n").split("\n")):
            out.append(f"printf '%s\\n' {quoted(line)} {'>>' if n else '>'} {rel}")
    return out


def build():
    scripts = {}
    for f in sorted((ROOT / "scripts").glob("*.sh")):
        lines = []
        for line in f.read_text().split("\n"):
            lines += files(line.split()[1]) if line.startswith("#files ") else [line]
        scripts[f.name] = "\n".join(lines)
        assert len(scripts[f.name]) <= 20000, f"{f.name} is too long for a profile"
    assert len(scripts) <= 20, "a profile holds 20 scripts"
    return {"id": "ovos-guide", "name": "A Guide to the OVOS Universe",
            "description": "Read along and try it: the terminal is open beside Emkay, and the book's experiments are in ~/scripts.",
            "lang": "en-US", "base": "full", "persist": "once", "terminal": True, "scripts": scripts}


profile = build()
(ROOT / "profile").mkdir(exist_ok=True)
(ROOT / "profile/ovos-guide.json").write_text(json.dumps(profile, indent=1, ensure_ascii=False) + "\n")
if "--link" in sys.argv:
    print("https://app.emkay.ai/#setup=" + base64.urlsafe_b64encode(json.dumps(profile).encode()).decode().rstrip("="))
