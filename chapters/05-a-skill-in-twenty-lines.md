# 5. A skill in twenty lines

Part 2 makes one skill and lets it grow. It is about tea. By the end it can put the kettle on
(or say so), ask which kind you want, tell you when it is ready, count your cups and speak
two languages.

If you want it running while you read:

```
sh ~/scripts/05-tea.sh
```

It writes the skill to `~/tea`, starts it, and asks it a few questions. From then on it is yours.
Open the code with `nano ~/tea/ovos_skill_tea/__init__.py`, change something, and start it
again with `emkay skills load ~/tea`.

![The script starts the tea skill and asks it a few questions](../images/run-05-tea.png)

## Three files

A skill is an ordinary Python package. At its smallest it is three files:

```
tea/
├── pyproject.toml
└── ovos_skill_tea/
    ├── __init__.py
    └── locale/en-US/
        ├── ready.intent
        └── no_tea.dialog
```

(I count the locale folder as one. You'll have more of those.)

**What people say** goes in `ready.intent`:

<!-- code: guide:examples/tea/ovos_skill_tea/locale/en-US/ready.intent -->
```text
is (the|my) tea ready
how long until (the|my) tea is ready
```

`(the|my)` means either one. There is a little more to that notation, and it comes in the next chapter.

**What the assistant says** goes in `no_tea.dialog`:

<!-- code: guide:examples/tea/ovos_skill_tea/locale/en-US/no_tea.dialog -->
```text
There is no tea on the way. Shall we do something about that?
```

**What happens in between** is Python. The very first version is this:

```python
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class TeaSkill(OVOSSkill):

    @intent_handler("ready.intent")
    def handle_ready(self, message):
        self.speak_dialog("no_tea")
```

No sentence, in any language, is written in the code. That is a rule worth keeping from day
one, and it will pay you back in the next chapter.

## Letting OVOS find it

OVOS doesn't search your disk for skills. A package *says* that it has one, in
`pyproject.toml`:

<!-- code: guide:examples/tea/pyproject.toml -->
```toml
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "ovos-skill-tea"
version = "0.1.0"
description = "Puts the kettle on - the example skill of the OVOS guide"
license = "Apache-2.0"
requires-python = ">=3.10"
dependencies = ["ovos-workshop>=0.0.15,<10.0.0"]

[project.entry-points."opm.skill"]
"ovos-skill-tea.guide" = "ovos_skill_tea:TeaSkill"

[tool.setuptools]
packages = ["ovos_skill_tea"]

[tool.setuptools.package-data]
ovos_skill_tea = ["locale/**/*"]
```

The two lines under `[project.entry-points."opm.skill"]` do the work. On the left is the
skill's id, and it has to be unique in the whole world. The habit is the name, a dot, and who you are. On the right
is where the class is.

When ovos-core starts, it asks Python for every installed package with an `opm.skill` entry. There is
nothing to register and no list to edit. Install the package and the skill is there. Uninstall it, and it
is gone.

## What you got for free

That tiny class can already be stopped by voice, has its own settings and its own folder to keep files
in, knows the language it was spoken to in, and answers the person who asked and nobody else. All of
it comes from `OVOSSkill`. Most of part 2 is about finding out what is in there.

## Where to write it

Any text editor will do, and the script above only used a terminal. But there are more comfortable places, and
they are all gathered at **[dev.emkay.ai](https://dev.emkay.ai)**. Every one of them runs in the browser with Emkay next to what you
are making, so you hear it a moment later:

| | For you, if |
|---|---|
| **[Emkay Blocks](https://blocks.emkay.ai)** | you have never written code, or you want to make one with a child |
| **[Emkay Code](https://dev.emkay.ai/code/)** | you want a real editor: VS Code, on your own computer or in the browser |
| **[Emkay Terminal](https://dev.emkay.ai/terminal/)** | you like it here |

**Emkay Blocks** is like Scratch. You snap *when someone says* together with *say*, and try it. What comes out is an ordinary skill
with the same files as the tea skill, and there is a tab that shows you the code. It is a good way to
learn what the code does, even if you mean to write it by hand.

**Emkay Code** is an extension for VS Code. It can start a skill from a template, and Emkay picks it up again every time you save. Ctrl+click on
`"ready.intent"` opens that file. If a language is missing a sentence, the editor tells you. And you can put a breakpoint in a handler, say the sentence out
loud, and watch the skill stop in the middle.
<!-- about: code/README.md#What it does -->

You can move from blocks to code when you outgrow them, and back again if you like. If you'd rather be taught, there is a set of small
lessons, *Learn to code*, in both. Emkay gives you a problem, and then tries your solution by talking to it.

## A real one: the fart skill

My own first skills weren't much bigger. The fart skill is still around, and
[its code](https://github.com/andlo/ovos-skill-fart) is a good second thing to read. It plays a sound, and if you ask
whether it farted, it lies. Then, when you ask again:

<!-- code: ovos-skill-fart/__init__.py#FartSkill.handle_accuse -->
```python
@intent_handler("accuse.intent")
def handle_accuse(self, message: Message):
    """"Did you fart?" """
    if not self.recently_farted():
        self._face(FACE_OFFENDED)
        self.speak_dialog("deny")
    elif self.lie_first and not self.has_denied:
        self.has_denied = True
        self._face(FACE_LYING)
        self.speak_dialog("deny")
    else:
        self._face(FACE_CONFESSING)
        self.speak_dialog("confess")
```

Three outcomes, one intent, and nothing you haven't seen in this chapter. The only thing it needs
to *remember* is whether it has already lied. That is the whole joke, and it is
what makes it feel like someone rather than something.

### And once more, without any code

I made the same skill again [in Emkay Blocks](https://github.com/andlo/ovos-skill-fart-blocks), to see if it could be done:

![The fart skill made of blocks: it lies the first time, and confesses the second](../images/fart-blocks.png)

Find *did you fart* in the middle. Under it is an *if* with three ways out: it hasn't farted, it hasn't lied yet, or it has to
confess. That is the function you just read, block by block. This is the code Emkay Blocks makes from them:

<!-- code: ovos-skill-fart-blocks/ovos_skill_fart_blocks/__init__.py#FartMadeOfBlocksSkill.handle_did_you_fart -->
```python
@intent_handler("did_you_fart.intent")
def handle_did_you_fart(self, message):
    """Who did it? Not me – and offended, when it really wasn't. A lie the first time, the truth the second."""
    if not self.farted:
        _face_expression(self, "skeptical", 4)
        my_blocks.it_wasn_t_me(self)
    elif self.settings.get("lie_first") and not self.lied:
        self.lied = True
        self._face_steps_building = []
        _face_expression(self, "shy", 2)
        _face_expression(self, "look-right", 3)
        _face_steps(self, self._face_steps_building)
        self._face_steps_building = None
        my_blocks.it_wasn_t_me(self)
    else:
        self._face_steps_building = []
        _face_expression(self, "shy", 1.5)
        _face_expression(self, "laughing", 3)
        _face_steps(self, self._face_steps_building)
        self._face_steps_building = None
        self.speak_dialog("say_4")
```

[Open it in Emkay Blocks](https://blocks.emkay.ai/?open=andlo/ovos-skill-fart-blocks), and change what it says when it is caught. That may well be
the quickest way there is to a skill of your own.

## Look it up

[Your first skill](https://openvoiceos.github.io/beta-technical-manual/first-skill/) · [how a skill is laid out](https://openvoiceos.github.io/beta-technical-manual/skill-structure/) · [the skill class](https://openvoiceos.github.io/beta-technical-manual/ovos-skill/) ·
[Emkay Dev](https://dev.emkay.ai) · [good habits](https://openvoiceos.github.io/beta-technical-manual/skill-best-practices/)
