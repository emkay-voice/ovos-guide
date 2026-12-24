# <img src='https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/icon.svg' width='50' height='50' style='vertical-align:bottom'/> A Guide to the OVOS Universe

<a href="https://emkay.ai/ovos-guide/"><img src="images/cover.jpg" alt="The cover" width="260"></a> <img src="images/draft.svg" alt="DRAFT" width="260">

**This is a draft.** It is all here and you can read it, but it has mistakes in it that nobody has found yet. If you find one,
please [tell me](https://github.com/emkay-voice/ovos-guide/issues).

How an open voice assistant works, why it is built that way, and how to make something with it.
For nerds and half-nerds. To be read from one end to the other; for looking things up there is
[OVOS' technical manual](https://openvoiceos.github.io/beta-technical-manual/).

**Read it at [emkay.ai/ovos-guide](https://emkay.ai/ovos-guide/)**, as a [PDF](https://emkay.ai/ovos-guide/ovos-guide.pdf), or here on GitHub from
[chapters/00-before-you-start.md](chapters/00-before-you-start.md).

## The other books

| | |
|---|---|
| **[My First Guide to the OVOS Universe](https://emkay.ai/ovos-guide/mini/)** | For the mini-nerds, from about 12 years. Blocks, a face, detective work, a terminal and a little Python, and pages for teachers and parents. Also a draft. It lives in [books/mini](books/mini). |

Every folder in `books/` with a `book.toml` becomes a book of its own at `emkay.ai/ovos-guide/<folder>/`, with a front page, a PDF and an
edition. `python tools/books.py` makes them all, and `tools/books.py` says how the boxes are written.

## How it stays true

| When this changes | What happens |
|---|---|
| code shown in the book, the default pipeline, the old and new names, versions | `sync` fetches it again; every night it is published by itself, and noted in `CHANGES.md` |
| code or a specification the text *rests on* | the passage is put on the list "Passages to read again" |
| a proposed specification, in OVOS' repo or somebody's fork (now OVOS-FACE-1, OVOS-HOME-1 and OVOS-IOT-1) | the same, section by section; and it says so when it is merged |
| a page in the technical manual disappears | dead link on the list |
| OVOS itself, so an example no longer works | the examples' tests fail |
| Emkay, so an experiment answers something else | `shots.py` runs every script in a real Emkay, and fails |

```
python tools/guide.py fetch      # every repo and draft in sources.toml, into ../src
python tools/guide.py sync       # what refreshes itself
python tools/guide.py check      # what a person must read again
python tools/guide.py accept chapters/14-lamps-and-houses.md     # read, and still true
python tools/profile.py --link   # the book's profile, as a link
python tools/shots.py            # run the scripts in Emkay, take the pictures
python tools/pages.py            # the web pages
python tools/pdf.py              # the PDF, beside them
python tools/cover.py            # a new cover, from tonight's map
```

What it can't see: something that changes in a place no passage points to. When you write about a
function or a section, point to it (`<!-- about: … -->`, `<!-- spec: … -->`).

## What is where

- `chapters/` the text, `images/` pictures and terminal answers from a real run
- `examples/` the tea skill, the pirate and the lamp, with their tests
- `scripts/` the experiments; `profile/` the Emkay that has them
- `books/` the other books, with their own chapters, pictures, examples and Emkay profile
- `sources.toml` where the facts come from; `guide.lock.json` what each passage was last read against

## License

Apache-2.0. Made by [Andreas Lorensen](https://github.com/andlo). The excerpts and the picture from
[ovos-skill-fart](https://github.com/andlo/ovos-skill-fart) and
[ovos-skill-fart-blocks](https://github.com/andlo/ovos-skill-fart-blocks) are GPL-3.0-or-later, as those skills are.
The OVOS logo on the cover is [OpenVoiceOS'](https://github.com/OpenVoiceOS/ovos_assets) (CC0), and the stars are the repos on
[OVOS Atlas](https://emkay.ai/atlas/).
The stamp comes off with `draft = false` in `sources.toml`.
