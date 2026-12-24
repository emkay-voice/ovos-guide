"""The mini book's own Emkay: python books/mini/profile.py [--link]  ->  books/mini/profile/mini-nerds.json"""
import base64, json, pathlib, sys

argv, sys.argv = sys.argv, sys.argv[:1]
import importlib.machinery; big = importlib.machinery.SourceFileLoader("big", str(pathlib.Path(__file__).resolve().parent.parent.parent / "tools/profile.py")).load_module()                       # tools/profile.py: `#files` in a script
HERE = pathlib.Path(__file__).resolve().parent
scripts = {}
for f in sorted((HERE / "scripts").glob("*.sh")):
    lines = []
    for line in f.read_text().split("\n"):
        lines += big.files(line.split()[1]) if line.startswith("#files ") else [line]
    scripts[f.name] = "\n".join(lines)
p = {"id": "mini-nerds", "name": "My First Guide to the OVOS Universe", "lang": "en-US", "base": "full", "persist": "once", "terminal": True,
     "description": "For the mini-nerds: the terminal is open beside Emkay, and there is a biscuit to find.", "scripts": scripts}
(HERE / "profile").mkdir(exist_ok=True)
(HERE / "profile/mini-nerds.json").write_text(json.dumps(p, indent=1, ensure_ascii=False) + "\n")
if "--link" in argv:
    print("https://app.emkay.ai/#setup=" + base64.urlsafe_b64encode(json.dumps(p).encode()).decode().rstrip("="))
