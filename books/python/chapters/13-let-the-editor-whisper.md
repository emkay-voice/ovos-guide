# 13. Let the editor whisper

We've been using `nano` up to now, and that's been on purpose. It doesn't help you with anything. It was only you and the letters, and that way you got to see what's really there.

But nobody works like that. When you're going to write something that's longer than a cake, you want somebody sitting beside you.

[**Emkay Code**](https://code.emkay.ai) is a code editor in the browser. There's nothing to install on your computer. The skill's on the left, and on the right is an Emkay that's got the skill in it. Every time you save, it's loaded again.

:::try
This is the only chapter that isn't in the book's Emkay. Everything here is done in Emkay Code.
:::

The first time, it takes [three clicks to get it going](https://dev.emkay.ai/code/start/). Then choose **New skill…** → *A plain skill*, and call it *cake*. There's something in it already. Take that out, and put the nine lines from chapter 2 there instead.

## Hold the mouse over it

This is the best one. Hold the mouse over a word, and **wait a moment**:

![The mouse is over speak in the cake skill, and a box says: speak(utterance: str, expect_response: bool = False, …). Speak a sentence.](../images/hover.png)

It tells you what it is and what it can do. You can do that with everything: `intent_handler`, `OVOSSkill`, `random.choice`. It's the same thing you got from `help( )` in chapter 5, only without having to leave what you're doing.

There's a lot of text in it. You only need to read the top line:

> `speak(utterance: str, expect_response: bool = False, wait: … = False, meta: … = None)`

- `utterance: str`: the first thing it wants is a **text**. There isn't any `=` after it, so you **have to** give it that one.
- `expect_response: bool = False`: this one's *yes or no*. If you don't say anything, it's no. So you can leave it out.
- The rest are the same: they're things you *can* say if you want to.

*Expect response*? You read on: it's for making Emkay listen straight away when it's finished speaking. So now you know how to ask somebody a question. You didn't look it up. It was there, under the mouse.

```python skill
        self.speak("Would you like some cake?", expect_response=True)
```

:::word argument
What you put in the brackets. Nobody's angry. You can put them in the right order, or say what they're called: `expect_response=True`.
:::

## Write a dot, and wait

![After self.sp there's a list: speak, speak_dialog, stop, settings_path and more.](../images/complete.png)

`self`, dot. Out comes a list of **everything the skill can do**. Write a letter or two more, and there's less to choose from. Press Enter or Tab, and it finishes the word for you.

It's a great way of never spelling anything wrong again. And it's a great way of *finding* things. If you're wondering whether something can be done, write the dot and go for a walk down the list.

(Those with a `_` in front are the skill's private ones. Leave them be.)

And when you write the first bracket, `self.speak(`, then the top line from before comes up by itself and stays there while you type. It highlights the one you've got to.

## The wavy line

![There's a wavy line under cake.intent, and a box: There is no cake.intent in locale. The quick fix makes it.](../images/missing.png)

A wavy line under something means: *are you sure?*

This one's caught the mistake from chapter 4, the one that doesn't say anything. `cake.intent` isn't there. In the terminal you got `0 intents` and had to go looking in the log. Here it's told you **before you've even saved**. And if you press *Quick Fix*, it makes the file for you.

Hold the mouse over `"cake.intent"` when it *is* there, and it shows you the sentences that are in it. Hold down Ctrl and click, and you're there.

## Go and see how it's done

Put the cursor on `OVOSSkill`, and press **F12**.

You've just gone through the floor. That's the skill that yours is made from: the real one, with everything it can do. Find `def speak`. There it is. It's Python, all of it, and you know most of the words by now.

You can't break anything in there, you can only look. **Alt + ←** brings you home.

There's hardly a button you can learn more from. Every time you wonder *"how on earth do they do that?"*, there's a key that answers.

:::hood Who's whispering?
The editor doesn't know Python by itself, and it certainly doesn't know OVOS. It asks **Emkay**, the one standing on the right. It's got the whole of OVOS in it, in just those editions that your skill's going to run with. So what you're told is true *here*, and not only in some manual from last year.

That's also why it doesn't say anything until Emkay's started. And the first time, you'll need to wait for a few seconds.
:::

## It's allowed to be wrong

It helps with *how a thing's spelt*. It doesn't help with *whether it was a good idea*. The skill from chapter 8 that says *My favourite* to everything? Not a single wavy line.

It's the one sitting next to you with the dictionary. You're the one who's writing.

:::break Without looking anything up
Use only the mouse, the dot and F12, and find out:

1. What does `self.speak_dialog` want in its brackets?
2. Is there something in a skill that can ask a question and wait for **yes or no**?
3. Is there something that can do something *later*?

(They begin with `a` and `s`.)
:::

## Look it up

[Emkay Code: the first time](https://dev.emkay.ai/code/start/) ·
[Making skills, in the manual](https://emkay.ai/manual/15-making-skills.html) ·
[The code editor itself](https://code.visualstudio.com/docs/editor/intellisense)
