"""Make the Emkay that comes with a book: one link starts it with the terminal open and the book's scripts in ~/scripts.

  python tools/profile.py [book …]         writes books/<book>/profile/<name>.json   (every book, if you name none)
  python tools/profile.py <book> --link    and prints a link with the whole profile in it

The name and what it says are under [profile] in book.toml. A script from the book's scripts/*.sh goes in as it is.
`#files <folder>` in one becomes the lines that write that folder's files, so the reader's skill is the tested one.
`#files <folder> as <name>` writes them in ~/<name>.
"""
import base64, json, pathlib, sys, tomllib

BOOKS = pathlib.Path(__file__).resolve().parent.parent / "books"


def quoted(line):
    return '"' + line.replace("\\", "\\\\").replace('"', '\\"').replace("$", "\\$").replace("`", "\\`") + '"'


def files(book, folder, _as=None, name=None):
    base = book / folder
    out, made = [], set()
    for f in sorted(base.rglob("*")):
        rel = f.relative_to(base.parent)
        rel = pathlib.Path(name, *rel.parts[1:]) if name else rel
        if not f.is_file() or "tests" in rel.parts or "test" in rel.parts or "__pycache__" in rel.parts or ".egg-info" in str(rel) or any(p.startswith(".") for p in rel.parts):
            continue
        if str(rel.parent) not in made:
            made.add(str(rel.parent))
            out.append(f"mkdir -p {rel.parent}")
        for n, line in enumerate(f.read_text().rstrip("\n").split("\n")):
            out.append(f"printf '%s\\n' {quoted(line)} {'>>' if n else '>'} {rel}")
    return out


def build(book):
    conf = tomllib.loads((book / "book.toml").read_text())
    name, scripts = conf["profile"]["file"], {}
    for f in sorted((book / "scripts").glob("*.sh")):
        lines = []
        for line in f.read_text().split("\n"):
            lines += files(book, *line.split()[1:]) if line.startswith("#files ") else [line]
        scripts[f.name] = "\n".join(lines)
        assert len(scripts[f.name]) <= 20000, f"{f.name} is too long for a profile"
    assert len(scripts) <= 20, "a profile holds 20 scripts"
    profile = {"id": name, "name": conf["title"], "description": conf["profile"]["description"],
               "lang": "en-US", "base": "full", "persist": "once", "terminal": True, "scripts": scripts}
    (book / "profile").mkdir(exist_ok=True)
    (book / f"profile/{name}.json").write_text(json.dumps(profile, indent=1, ensure_ascii=False) + "\n")
    return "https://app.emkay.ai/#setup=" + base64.urlsafe_b64encode(json.dumps(profile).encode()).decode().rstrip("=")


if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if not a.startswith("-")]
    for toml in sorted(BOOKS.glob("*/book.toml")):
        if (not names or toml.parent.name in names) and "[profile]" in toml.read_text():
            link = build(toml.parent)
            if "--link" in sys.argv:
                print(link)
