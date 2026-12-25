# For teachers and parents

This page is for the grown-up. (If you are twelve and reading it anyway: good. There are no secrets here.)

## What it is

A book for children of about 11 to 14 who are comfortable with a computer. They make voice skills with blocks, talk to them, break them on purpose and
find out why. Later they look at the Python beneath. You don't need to know programming to be in the room. The most useful thing you can say is
*"what did you think would happen?"*

It is a draft, and it hasn't been tried in a classroom yet. If you try it, we would love to hear
[how it went](https://github.com/orgs/emkay-voice/discussions/categories/teachers).

## No accounts, and no data centre

This is why we think it suits a school:

- **Nobody logs in.** No names, no e-mail addresses, no passwords, and nothing to pay.
- **Everything runs in the pupil's own browser.** The speech recognition, the voice, the thinking and the skills. What the children say is not sent to a data
  centre.
- **You can check it.** Chapter 1 lets the class pull the plug and see for themselves. The X-ray shows, for every single question, what left the device. *What was sent
  out?* in the listening menu is a log of it.
- **What they make stays with them**, in the browser or as a file they save.

The honest small print:

| | |
|---|---|
| **The first start needs the internet** | Emkay is downloaded into the browser. In our test it came from `app.emkay.ai`, `huggingface.co` and its servers (the voice and the ears), and `pypi.org` with `files.pythonhosted.org` (Python packages). A school network has to let those through. Blocks is at `blocks.emkay.ai`. |
| **Some questions need the internet** | The weather, news and Wikipedia ask a service. Say *go offline*, and Emkay asks nobody. |
| **Not now** | While the voice is being fetched, Emkay may offer to use OpenVoiceOS' servers meanwhile. Answer *Not now*. On small or old devices, check that the corner says **On this device**. |
| **Visits are counted** | The web page loads a visitor counter from Cloudflare. It isn't told what anybody says. |
| **Shared computers** | What is saved in a browser can be seen by the next one who uses it. Let the children save their blocks as a file, and use *Skill ▾ → New* before they leave. |

## What they learn

| Chapter | They make | They learn |
|---|---|---|
| 1. Say hi to Emkay | an experiment with the plug pulled out | what a data centre is; what runs where; checking a claim instead of believing it |
| 2. Your first skill | a monster check | input and output, sequence, that a computer compares and doesn't understand |
| 3. It wasn't me | a skill that lies once | variables, true and false, *if* and *else*, trusting other people's code |
| 4. Emkay asks you | a quiz with points | conversation, counting, checking an answer |
| 5. Dice, rockets and eggs | a die, a countdown and a timer | chance, loops, events |
| 6. Give Emkay a face | a small performance | timing, that *how* matters as much as *what*, designing for people who can't see or hear it |
| 7. The case of the wrong answer | a detective's report | systematic fault-finding: guess, look, compare, stop at the first thing that's wrong |
| 8. White text on black | a treasure hunt in a terminal | exact commands, files and folders, searching, reading an error message |
| 9. Secret messages | a note on the bus, and a break-in | how programs talk to each other; why passwords don't belong in code; what you may and may not try |
| 10. Taking the costume off | a change in real Python | blocks and text say the same; `=` and `==`; finding the line that matters in a long error |
| 11. Is it clever, or is it guessing? | a story written by guessing | what a language model does, why it makes things up, when to trust it |
| 12. Show it to somebody | a test on a real person | user tests, saving, copyright and licences, thinking before sharing |
| 13. The rest of the universe | a choice of where to go | pipelines, plugins, hardware, specs, licences, GitHub |

## A lesson

Each chapter is meant for about an hour, a little more with the missions. We think it will work well like this:

1. **Start Emkay first.** The first start takes minutes, and with a whole class on one network it takes longer. Do it the day before, on the same computers and in the same
   browser.
2. **Build in pairs.** One has the mouse, the other reads aloud. Swap at every heading.
3. **Break it together.** The red boxes are the heart of the book. Ask for a guess before anybody presses *Try it*.
4. **Let them type.** Twenty children saying "Hey Emkay" at once is great fun, and nothing works.
5. **End with a show.** Five minutes where the pairs try each other's skills.

Good questions for afterwards:

- Emkay said "It wasn't me". Did it *lie*? Can a computer lie?
- It didn't understand *are there monsters in my wardrobe*. Why not? How did *you* understand it?
- In chapter 9 you broke in. When is that all right, and when isn't it?
- A language model was *sure*, and wrong. Has that ever happened to you?
- What would you like a gadget at home to ask you before it sends something out?

## A teacher for the pupils

Emkay has a **Code Teacher** they can talk to. It explains ideas, asks questions and gives them time. In Blocks there is *Learn to code*, where Emkay gives a problem and
tries the solution by talking to it. The two go with chapters 2 to 6 and 10.

- [An Emkay with the teachers in it](https://app.emkay.ai/?setup=school-mads-12), set up for a pupil of twelve called Mads. Say *teach me programming*. Its first questions are about reading Python, so chapters 2 and 3
  come first.
- [The Code Teacher's own guide](https://github.com/emkay-voice/ovos-skill-code-teacher/blob/main/docs/guide/README.md) for teachers and parents, with lesson plans, worksheets and a map of topics year by
  year. The map is Emkay's own reading of *teknologiforståelse* in the Danish curricula from 2027/28, and not an official one.

If a child tells a teacher in Emkay something serious, it answers kindly and points to a grown-up and a helpline. Those texts have not been reviewed yet by people who work with children. It is a
computer, and never a replacement for you.

## Where there is more

| If a child asks about | Go to |
|---|---|
| more problems to solve | *Learn to code* in [Blocks](https://blocks.emkay.ai) |
| real code | [Emkay Code](https://dev.emkay.ai/code/) |
| how it works inside | [A Guide to the OVOS Universe](https://emkay.ai/ovos-guide/universe/), which is for you too |
| absolutely everything | [OpenVoiceOS' technical manual](https://openvoiceos.github.io/beta-technical-manual/) |
| what is sent where | [Privacy you can check](https://emkay.ai/manual/11-privacy.html) |
