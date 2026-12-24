"""Run the mini book's terminal chapters in a real Emkay, started from its own profile:  python books/mini/shots.py
Writes images/t_*.txt and .png, and ends with an error when something isn't as the book says."""
import json, os, pathlib, subprocess, sys, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "tools"))
import shots                                # tools/shots.py: a real Emkay with a terminal
from playwright.sync_api import sync_playwright
shots.OUT = HERE / "images"
RUN = [  # name, line, seconds, what the book says it shows, picture
    ("t_date", "date", 5, "20", False), ("t_whoami", "whoami", 5, "emkay", False),
    ("t_cowsay", 'cowsay "I am in a terminal"', 6, "I am in a terminal", True),
    ("t_speak", 'ovos-speak "I am the computer"', 6, "", False),
    ("t_house", "sh ~/scripts/treasure.sh", 15, "ready", False),
    ("t_tree", "tree ~/house", 6, "attic", True),
    ("t_ls", "cd ~/house && ls", 6, "kitchen", False), ("t_cat", "cat start.txt", 6, "kitchen", False),
    ("t_shed", "cat garden/shed/spider.txt", 6, "attic", False),
    ("t_oops", "cat fridge.txt", 6, "", False),
    ("t_boxes", "ls attic", 6, "box9", False),
    ("t_find", "cat attic/*", 6, "biscuit", False),
    ("t_grep", "grep -r found attic", 6, "box9", True),
    ("t_wink", """bus emit ovos.face.expression '{"name": "wink", "seconds": 5}'""", 4, "", True),
    ("t_say", """bus emit ovos.utterance.speak '{"utterance": "There is a spider on your head"}'""", 5, "", False),
    ("t_agent", "sh ~/scripts/agent.sh", 40, "awake", False),
    ("t_knock0", "bus emit agent.knock", 6, "", False),
    ("t_knock1", """bus emit agent.knock '{"password": "please"}'""", 6, "", False),
    ("t_knock2", """bus emit agent.knock '{"password": "banana"}'""", 6, "", False),
    ("t_grepw", "grep -rn PASSWORD ~/agent", 6, "banana", True),
    ("t_xray", 'xray "are you a spy"', 40, "agent", True),
    ("t_joke", 'xray "tell me a joke"', 40, "joke", True),
    ("t_door", 'xray "is there a monster in the fridge"', 40, "", True),
    ("t_none", 'xray "blorp the zonk"', 40, "", False),
    ("t_typo", "cowsya hello", 6, "cowsya", False),
    ("t_room", """cd ~/house && mkdir bathroom && echo "It is wet in here" > bathroom/note.txt && cat bathroom/note.txt""", 8, "wet", False),
    ("t_play", """printf '%s\\n' 'bus emit ovos.face.expression' 'sleep 1' 'echo the end' > play.sh; sh play.sh""", 12, "the end", False),
    ("t_evil", """bus emit ovos.face.expression '{"name": "evil", "seconds": 5}'""", 4, "", False),
    ("t_word", "sed -i s/banana/pickle/ ~/agent/ovos_skill_agent/__init__.py; grep -rn pickle ~/agent; emkay skills load ~/agent", 40, "loaded", False),
    ("t_broken", """sed -i 's/PASSWORD = "/PASSWORD = /' ~/agent/ovos_skill_agent/__init__.py; emkay skills load ~/agent""", 40, "did not load", False),
    ("t_log", "ologs -l error | tail -n 8", 10, "SyntaxError", True),
]


def main():
    link = subprocess.run([sys.executable, str(HERE / "profile.py"), "--link"], capture_output=True, text=True, check=True).stdout.strip()
    proxy, wrong = os.environ.get("HTTPS_PROXY"), []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), proxy={"server": proxy} if proxy else None,
                              args=["--autoplay-policy=no-user-gesture-required", "--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream", "--enable-unsafe-swiftshader"])
        e = shots.Emkay(b.new_context(viewport={"width": 1280, "height": 800}, locale="en-US").new_page())
        try:
            e.start(link)
            # what Emkay says out loud, kept for the check: the last words on the bus
            for name, line, secs, want, picture in RUN:
                got = e.run(line, secs, name, picture)
                time.sleep(1.2)
                if name in ("t_wink", "t_speak", "t_knock0", "t_knock2", "t_evil"):
                    e.page.screenshot(path=str(shots.OUT / f"{name}_all.png"))
                if want not in got or ("command not found" in got and name != "t_typo"):
                    wrong.append(name)
        finally:
            b.close()
    print("not as the book says: " + ", ".join(wrong) if wrong else "all as the book says")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
