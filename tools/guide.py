"""Keep a book in step with the code and the specifications.

  guide.py fetch      get every repo and draft in sources.toml (into ../src)
  guide.py sync       refresh what refreshes itself: code, tables, versions, answers
  guide.py check      what a person must read again, and links that are dead
  guide.py report     the same, as the text of an issue
  guide.py accept [books/…/chapters/…]    "I have read it again, and it is still true"

A book takes part when it has a sources.toml, which says where its facts come from. --book chooses another one than universe.

Marks in a chapter (HTML comments, so readers never see them):

  refresh themselves
    <!-- code: repo/path.py#Class.method | from=text | to=text -->   the next ``` block
    <!-- code: guide:examples/tea/... #... -->    the same, from the book's own examples
    <!-- said: name -->            the next ``` block: what Emkay Terminal answered
    <!-- trace: name --> … <!-- /trace -->        a sentence recorded in ovos-core
    <!-- names --> … <!-- /names -->              the old and new names on the bus
    <!-- versions --> … <!-- /versions -->        what the book was last read against
    <!-- specs --> … <!-- /specs -->              every specification, and the proposed ones
    <!-- draft: home-1.md --> … <!-- /draft -->   how far a proposed spec has come

  need a person when they change
    <!-- about: repo/path.py#Class.method -->     the text rests on this code
    <!-- about: repo/README.md#A heading -->      … or on this section of a document
    <!-- spec: msg-1.md#5.1 -->                   the text rests on this section
"""
import argparse, ast, hashlib, json, pathlib, re, subprocess, sys, textwrap, tomllib

REPO = pathlib.Path(__file__).resolve().parent.parent
BOOK = sys.argv[sys.argv.index("--book") + 1] if "--book" in sys.argv else "universe"
ROOT = REPO / "books" / BOOK
LOCK = ROOT / "guide.lock.json"
CONF = tomllib.loads((ROOT / "sources.toml").read_text())
MARK = re.compile(r"<!-- (code|about|spec): (.+?) -->")
HARNESS = {"recognizer_loop:audio_output_start", "recognizer_loop:audio_output_end"}


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True).stdout.strip()


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()[:12]


# -- code ----------------------------------------------------------------------

def find(tree, dotted):
    node = tree
    for name in dotted.split("."):
        for child in ast.iter_child_nodes(node):
            names = [getattr(child, "name", None)]
            if isinstance(child, (ast.Assign, ast.AnnAssign)):
                targets = child.targets if isinstance(child, ast.Assign) else [child.target]
                names += [getattr(t, "id", None) for t in targets]
            if name in names:
                node = child
                break
        else:
            raise LookupError(dotted)
    return node


def symbol(src, ref):
    """(source, fingerprint). The fingerprint ignores comments, docstrings and
    layout: only a change in what the code does counts."""
    path, _, dotted = ref.partition("#")
    file = ROOT / path[6:] if path.startswith("guide:") else src / path
    text = file.read_text()
    if not dotted:
        return text.rstrip(), digest(text)
    if file.suffix == ".md":             # a section, by its heading
        m = re.search(rf"^(#+) {re.escape(dotted)}\s*$.*?(?=^#{{1,2}} |\Z)", text, re.S | re.M)
        if not m:
            raise LookupError(dotted)
        return m[0].rstrip(), digest(" ".join(m[0].split()))
    if file.suffix != ".py":             # a list in a .conf
        m = re.search(r'"%s"\s*:\s*\[(.*?)\]' % re.escape(dotted), text, re.S)
        if not m:
            raise LookupError(dotted)
        items = re.findall(r'"([^"]+)"', re.sub(r"//.*", "", m[1]))
        return "\n".join(items), digest("|".join(items))
    node = find(ast.parse(text), dotted)
    first = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
    source = textwrap.dedent("\n".join(text.splitlines()[first - 1:node.end_lineno]))
    for n in ast.walk(node):
        body = getattr(n, "body", None)
        if isinstance(body, list) and body and isinstance(body[0], ast.Expr) \
                and isinstance(getattr(body[0], "value", None), ast.Constant) \
                and isinstance(body[0].value.value, str):
            n.body = body[1:] or [ast.Pass()]
    return source, digest(ast.dump(node))


def excerpt(source, opts):
    lines = source.splitlines()
    def at(needle, start=0):
        for i in range(start, len(lines)):
            if needle in lines[i]:
                return i
        raise LookupError(f"'{needle}' is no longer in the code")
    a = at(opts["from"]) if "from" in opts else 0
    b = at(opts["to"], a) if "to" in opts else len(lines) - 1
    return textwrap.dedent("\n".join(lines[a:b + 1]))


# -- specifications --------------------------------------------------------------

def spec_text(src, name):
    """A specification from main, or from the pull request it is proposed in."""
    repo = src / "architecture"
    if name in CONF["drafts"]:
        text = git(repo, "show", f"draft/{pathlib.Path(name).stem}:{name}")
        if not text:
            raise LookupError(f"{name} is not in {CONF['drafts'][name]} (run fetch?)")
        return text
    return (repo / name).read_text()


def pull(name):
    """'OpenVoiceOS/architecture#303' -> (repo, number, address)"""
    repo, number = CONF["drafts"][name].split("#")
    return repo, number, f"https://github.com/{repo}/pull/{number}"


def spec_head(text):
    """(title, id, version, status) from the top of a specification"""
    m = re.search(r"\*\*Spec ID:\*\* (\S+) · \*\*Version:\*\* (\S+) · \*\*Status:\*\* (\w+)", text)
    return (text.split("\n", 1)[0].lstrip("# "), *m.groups()) if m else None


def specs_table(src):
    rows = []
    for f in sorted((src / "architecture").glob("*.md")):
        head = spec_head(f.read_text())
        if head:
            title, sid, version, status = head
            title = re.sub(r"( Bus Contract)? Specification$", "", title)
            rows.append((sid, f"| [{sid}](https://github.com/OpenVoiceOS/architecture/blob/dev/{f.name}) | {title} | {status} |"))
    for name in CONF["drafts"]:
        title, sid, version, status = spec_head(spec_text(src, name))
        title = re.sub(r"( Bus Contract)? Specification$", "", title)
        rows.append((sid, f"| [{sid}]({pull(name)[2]}) | {title} | *proposed* |"))
    return "| | About | Status |\n|---|---|---|\n" + "\n".join(r for _, r in sorted(rows))


def spec_section(src, ref):
    name, _, number = ref.partition("#")
    text = spec_text(src, name)
    if not number:
        return digest(text)
    m = re.search(rf"^(#+) {re.escape(number)}\.? .*?(?=^#{{1,6}} |\Z)", text, re.S | re.M)
    if not m:
        raise LookupError(f"section {number}")
    # wrapping is not a change
    return digest(" ".join(m[0].split()))


def draft_box(src, names):
    says = []
    for name in names.split():
        sid = spec_head(spec_text(src, name))[1]
        if name in CONF["drafts"]:
            repo, number, url = pull(name)
            says.append(f"{sid} is proposed in [{repo}#{number}]({url}) and not agreed yet.")
        else:
            says.append(f"{sid} is in [the architecture repo](https://github.com/OpenVoiceOS/architecture/blob/dev/{name}), still a draft.")
    return ("> **Moving ground.** " + " ".join(says) + " Names and fields here can change before you read this. "
            "The idea behind them is steadier than the spelling.")


# -- tables ------------------------------------------------------------------------

def trace_table(name):
    t = json.loads((ROOT / "traces" / f"{name}.json").read_text())
    rows = []
    for s in t["steps"]:
        if s["type"] in HARNESS:
            continue
        rows.append(f"| {len(rows) + 1} | `{s['type'].replace(t['skill'], '<skill_id>')}` |")
        if s["type"] == "ovos.utterance.handled":
            break
    made = ", ".join(f"{k} {v}" for k, v in t["versions"].items())
    return "| | Message |\n|---|---|\n" + "\n".join(rows) + f"\n\n*Recorded with {made}.*"


def names_table(src):
    """Every pair in ovos-spec-tools' MIGRATION_MAP, read without importing it."""
    tree = ast.parse((src / "ovos-spec-tools/ovos_spec_tools/messages.py").read_text())
    enum = {a.targets[0].id: a.value.value for a in find(tree, "SpecMessage").body
            if isinstance(a, ast.Assign) and isinstance(a.value, ast.Constant)}
    pairs = find(tree, "MIGRATION_MAP").value
    rows = [f"| `{k.value}` | `{enum[v.attr]}` |" for k, v in zip(pairs.keys, pairs.values)]
    return "| In Mycroft's days | In the specification |\n|---|---|\n" + "\n".join(rows)


def version(repo):
    for f in sorted(repo.rglob("version.py")):
        n = dict(re.findall(r"^VERSION_(\w+) = (\d+)", f.read_text(), re.M))
        if "MAJOR" in n:
            return f"{n['MAJOR']}.{n['MINOR']}.{n['BUILD']}" + (f"a{n['ALPHA']}" if n.get("ALPHA", "0") != "0" else "")
    return "?"


def versions_table(src):
    rows = [f"| {p} | {version(src / p)} | {git(src / p, 'log', '-1', '--format=%cs')} |" for p in CONF["versions"]["packages"]]
    return "| Package | Version | Last change |\n|---|---|---|\n" + "\n".join(rows)


# -- the commands --------------------------------------------------------------------

def fetch(src):
    src.mkdir(parents=True, exist_ok=True)
    for name, where in CONF["repos"].items():
        repo = src / name
        if repo.exists():
            git(repo, "fetch", "-q", "--depth", "1", "origin", "HEAD")
            git(repo, "checkout", "-q", "--detach", "FETCH_HEAD")
        else:
            subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{where}", str(repo)], check=True)
    for name in CONF["drafts"]:
        repo, number, _ = pull(name)
        stem = pathlib.Path(name).stem
        git(src / "architecture", "fetch", "-q", f"https://github.com/{repo}", f"+pull/{number}/head:draft/{stem}")
        print(name, "from", CONF["drafts"][name], git(src / "architecture", "log", "-1", "--format=%cs", f"draft/{stem}"))


def sync(src, ch):
    text = old = ch.read_text()
    def block(kind, make):
        nonlocal text
        text = re.sub(rf"<!-- {kind}(?:: (.+?))? -->\n.*?<!-- /{kind} -->",
                      lambda m: f"<!-- {kind}{': ' + m[1] if m[1] else ''} -->\n{make(m[1])}\n<!-- /{kind} -->", text, flags=re.S)
    def code(m):
        ref, *rest = [x.strip() for x in m[1].split(" | ")]
        body = excerpt(symbol(src, ref)[0], dict(x.split("=", 1) for x in rest))
        return f"<!-- code: {m[1]} -->\n```{m[2]}\n{body}\n```"
    text = re.sub(r"<!-- code: (.+?) -->\n```(\w*)\n.*?```", code, text, flags=re.S)
    text = re.sub(r"<!-- said: (.+?) -->\n```\n.*?```", lambda m: f"<!-- said: {m[1]} -->\n```\n"
                  + (ROOT / "images" / f"{m[1]}.txt").read_text() + "```", text, flags=re.S)
    block("trace", trace_table)
    block("names", lambda _: names_table(src))
    block("versions", lambda _: versions_table(src))
    block("specs", lambda _: specs_table(src))
    block("draft", lambda name: draft_box(src, name))
    if text != old:
        ch.write_text(text)
        print("updated", ch.name)


def note(changed):
    """A line in CHANGES.md about what the night fetched."""
    import datetime
    day = datetime.date.today()
    names = ", ".join("the back page" if c.startswith("99") else f"chapter {int(c[:2])}" for c in sorted(changed))
    log = ROOT / "CHANGES.md"
    log.write_text(log.read_text().replace("<!-- refreshed -->\n", f"<!-- refreshed -->\n- {day.day} {day:%B %Y}: {names}\n", 1))


def check(src, chapters, lock):
    found = []       # (chapter, kind, what)
    pages = {p.stem for p in (src / CONF["manual"]["repo"] / "docs").glob("*.md")}
    for ch in chapters:
        text, known = ch.read_text(), lock.get(ch.name, {})
        for m in MARK.finditer(text):
            kind, (ref, *rest) = m[1], [p.strip() for p in m[2].split(" | ")]
            key = f"spec {ref}" if kind == "spec" else ref
            try:
                if kind == "spec":
                    mark = spec_section(src, ref)
                else:
                    source, mark = symbol(src, ref)
                    if kind == "code":
                        excerpt(source, dict(p.split("=", 1) for p in rest))
            except (LookupError, FileNotFoundError) as e:
                found.append((ch.name, "gone", f"{key} ({e})"))
                continue
            old = known.get(key)
            if old != mark:
                found.append((ch.name, "changed" if old else "unread", key))
        for page in re.findall(re.escape(CONF["manual"]["url"]) + r"([\w-]+)/", text):
            if page not in pages:
                found.append((ch.name, "dead link", f"the manual has no page {page}"))
        for img in re.findall(r"\]\(\.\./(images/[^) ]+)", text):
            if not (ROOT / img).exists():
                found.append((ch.name, "dead link", img))
        for other in re.findall(r"\]\((\d\d-[\w-]+\.md)\)", text):
            if not (ROOT / "chapters" / other).exists():
                found.append((ch.name, "dead link", other))
    for name in CONF["drafts"]:
        if (src / "architecture" / name).exists():
            found.append(("sources.toml", "landed", f"{name} is merged: take it out of [drafts] and read its chapters again"))
    return found


def accept(src, chapters, lock):
    for ch in chapters:
        known = lock[ch.name] = {}
        for m in MARK.finditer(ch.read_text()):
            ref = m[2].split(" | ")[0].strip()
            if m[1] == "spec":
                known[f"spec {ref}"] = spec_section(src, ref)
            else:
                known[ref] = symbol(src, ref)[1]
    LOCK.write_text(json.dumps(lock, indent=1, sort_keys=True) + "\n")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["fetch", "sync", "check", "report", "accept"])
    p.add_argument("chapters", nargs="*")
    p.add_argument("--note", action="store_true", help="with sync: write in CHANGES.md what was refreshed")
    p.add_argument("--src", default=str(REPO.parent / "src"))
    p.add_argument("--book", default="universe")
    a = p.parse_args()
    src = pathlib.Path(a.src).resolve()
    chapters = [pathlib.Path(c).resolve() for c in a.chapters] or sorted((ROOT / "chapters").glob("*.md"))
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    if a.cmd == "fetch":
        return fetch(src)
    if a.cmd == "sync":
        before = {ch: ch.read_text() for ch in chapters}
        for ch in chapters:
            sync(src, ch)
        changed = [ch.name for ch in chapters if ch.read_text() != before[ch]]
        return note(changed) if a.note and changed else None
    if a.cmd == "accept":
        return accept(src, chapters, lock)
    found = check(src, chapters, lock)
    if a.cmd == "report":
        if found:
            print("The code or a specification has changed under these passages. Read them again, correct them, "
                  f"and say `python tools/guide.py accept books/{BOOK}/chapters/<name>` for each.\n")
        for name in sorted({f[0] for f in found}):
            print(f"### {name}\n" + "\n".join(f"- [ ] **{k}** – `{w}`" for n, k, w in found if n == name) + "\n")
        return None
    for f in found:
        print(f"{f[1].upper():10} {f[0]}: {f[2]}")
    print("all in step" if not found else f"{len(found)} to look at")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
