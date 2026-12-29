"""Run the terminal chapters in a real Emkay, started from the book's own profile:  python books/mini/shots.py
Writes images/t_*.txt and .png, and ends with an error when something isn't as the book says."""
import pathlib, sys, time

BOOK = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(BOOK.parent.parent / "tools"))
from emkay import emkay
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
    ("t_broken", """sed -i 's/PASSWORD = "/PASSWORD = /' ~/agent/ovos_skill_agent/__init__.py; emkay skills load ~/agent""", 40, "line 5: unterminated", False),
    ("t_log", "ologs -l error | tail -n 8", 10, "SyntaxError", True),
]


def main():
    wrong = []
    with emkay(BOOK) as (e, link):
        e.start(link)
        for name, line, secs, want, picture in RUN:
            got = e.run(line, secs, name, picture)
            time.sleep(1.2)
            if name == "t_wink":
                e.page.screenshot(path=str(BOOK / "images/t_wink_all.png"))
            if want not in got or ("command not found" in got and name != "t_typo"):
                wrong.append(name)
    print("not as the book says: " + ", ".join(wrong) if wrong else "all as the book says")
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
