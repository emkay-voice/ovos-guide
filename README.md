# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/icon.svg' width='50' height='50' style='vertical-align:bottom'/> Guides to the OVOS Universe

Free books about [OpenVoiceOS](https://openvoiceos.org/), the open voice assistant. The examples run in your browser, in
[Emkay](https://emkay.ai), so you can try everything while you read. The books keep themselves up to date.

**[See them all on the shelf: emkay.ai/ovos-guide](https://emkay.ai/ovos-guide/)**

| | |
|---|---|
| <a href="https://emkay.ai/ovos-guide/universe/"><img src="books/universe/images/cover.jpg" alt="The cover of A Guide to the OVOS Universe" width="230"></a> | **[A Guide to the OVOS Universe](https://emkay.ai/ovos-guide/universe/)**<br>*For nerds and half-nerds*<br><br>The whole story, from the moment you say something until you get an answer: skills, plugins, faces, houses, specifications and a machine of your own. 23 chapters, to be read from one end to the other.<br><br>[Read it online](https://emkay.ai/ovos-guide/universe/) · [PDF](https://emkay.ai/ovos-guide/universe/ovos-guide.pdf) · [What is new](books/universe/CHANGES.md) · [in this repo](books/universe) |
| <a href="https://emkay.ai/ovos-guide/mini/"><img src="books/mini/images/cover.jpg" alt="The cover of My First Guide to the OVOS Universe" width="230"></a> | **[My First Guide to the OVOS Universe](https://emkay.ai/ovos-guide/mini/)**<br>*For the mini-nerds ;-)*<br><br>Teach a talking robot to check for monsters, blame the dog and keep a secret. From about 12 years, with no account, no password and no data centre. 13 chapters, and pages for teachers and parents.<br><br>[Read it online](https://emkay.ai/ovos-guide/mini/) · [PDF](https://emkay.ai/ovos-guide/mini/mini-guide.pdf) · [What is new](books/mini/CHANGES.md) · [in this repo](books/mini) |

**They are both drafts.** You can read them from end to end, but they have mistakes in them that nobody has found yet. If you find one, or
something is hard to understand, please [tell me](https://github.com/emkay-voice/ovos-guide/issues). For looking things up there is
[OVOS' technical manual](https://openvoiceos.github.io/beta-technical-manual/).

## How they are made

The books are written by [Andreas Lorensen](https://github.com/andlo) together with Claude, an AI. A few rules hold for all of them:

- **What it says has been tried.** The examples are real skills, the pictures are from a real Emkay, and the answers are what it answered.
- **One book, one folder.** A book is Markdown and pictures. Everything else is made from that: the web pages, the PDF, the edition number.
- **Your own Emkay.** Each book comes with a profile: one link starts an Emkay with the terminal open and the book's experiments in it.
- **The code isn't copied.** Where a book shows OVOS' own code, it is fetched from the repo it lives in.

```
books/
  universe/          A Guide to the OVOS Universe
  mini/              My First Guide to the OVOS Universe
    book.toml          title, who it is for, colours, edition, draft or not
    chapters/          the text
    images/            the cover, the pictures, and what the terminal answered
    examples/          the skills in it, with their tests
    scripts/           the experiments, and profile/ the Emkay that has them
    shots.py           runs them in a real Emkay, and takes the pictures
    CHANGES.md         what is new
look/                how the books and their front pages look
tools/               what makes them, the same for all
```

`universe` has a little more, because it leans on OVOS' own code: `sources.toml` says where its facts come from, and `guide.lock.json` what
each passage was last read against.

## How they stay true

Every night a [workflow](.github/workflows/nightly.yml) asks if the books still tell the truth:

| When this changes | What happens |
|---|---|
| code shown in a book, the default pipeline, the old and new names, versions | it is fetched again and published by itself, and noted in `CHANGES.md` |
| code or a specification the text *rests on* | the passage is put on the list "Passages to read again" |
| a proposed specification, in OVOS' repo or somebody's fork (now OVOS-FACE-1, OVOS-HOME-1 and OVOS-IOT-1) | the same, section by section; and it says so when it is merged |
| a page in the technical manual disappears | dead link on the list |
| OVOS itself, so an example no longer works | the examples' tests fail |
| Emkay, so an experiment answers something else | `shots.py` runs every script in a real Emkay, and fails |

What it can't see: something that changes in a place no passage points to. When you write about a function or a section, point to it
(`<!-- about: … -->`, `<!-- spec: … -->`; [tools/guide.py](tools/guide.py) explains them all). And the skills made of blocks in the mini book are tried by hand.

## Work on them

```
pip install markdown playwright          # and Chrome, for the PDFs and the pictures

python tools/build.py                    # the shelf and every book, into site/
python tools/build.py mini --no-pdf      # just one, and quickly
python tools/profile.py mini --link      # a book's own Emkay, as a link
python books/mini/shots.py               # its experiments, in a real Emkay

python tools/guide.py fetch              # the code the universe book rests on, into ../src
python tools/guide.py sync               # what refreshes itself
python tools/guide.py check              # what a person must read again
python tools/guide.py accept books/universe/chapters/14-lamps-and-houses.md     # read, and still true
```

**A new book** is a new folder in `books/`, with a `book.toml`, a `chapters/01-….md`, an `images/cover.jpg` and a `CHANGES.md`. Copy the `book.toml` from one of the
others. The next time the site is made, the book is on the shelf, with a front page, a PDF and an edition of its own. Remember to put it in the table above.

`look = "paper"` is the look for grown-ups, and `look = "play"` the one for children, with a box for each kind of thing (`:::try`, `:::word`,
`:::break` …). [tools/build.py](tools/build.py) lists them.

The edition is `edition` in `book.toml`, raised by a person, and a last number that counts by itself. The red stamp comes off with `draft = false`.

## License

Apache-2.0. Made by [Andreas Lorensen](https://github.com/andlo). The excerpts and the picture from
[ovos-skill-fart](https://github.com/andlo/ovos-skill-fart) and
[ovos-skill-fart-blocks](https://github.com/andlo/ovos-skill-fart-blocks) are GPL-3.0-or-later, as those skills are.
The OVOS logo on the covers is [OpenVoiceOS'](https://github.com/OpenVoiceOS/ovos_assets) (CC0), and the stars are the repos on
[OVOS Atlas](https://emkay.ai/atlas/).
