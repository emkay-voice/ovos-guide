# 14. Somebody else's skill

Now we'll see if it's any use.

There's a skill in Emkay that can count. Say *count to three*, and it does. OpenVoiceOS made it. It's 110 lines long, and it's a real one, one that people use.

```text terminal
cat /opt/emkay/skills/ovos-skill-count.openvoiceos/__init__.py
```

(We're back in the book's Emkay and its terminal.) It's all right to feel a little faint. Don't read it from the top. **Nobody does that.**

## Find the notes on the doors

Look for the `@`s. That's where it starts, every time.

```text terminal
cd /opt/emkay/skills/ovos-skill-count.openvoiceos
grep -n "@intent_handler" __init__.py
```

It gives you the number of the line. Go and look at what's under it:

```python read
    @intent_handler("count_to_n.intent")
    def handle_how_are_you_intent(self, message):
```

There's only one door. Good. So there's one thing you can say to it, and this is where it begins.

But look at the name of the room. ***handle_how_are_you_intent***?

It's to do with counting! There's nothing about *how are you* in there. Do you know what I think has happened? Somebody was going to make a new skill. They took one they had, that said *Hello, how are you?*, and changed it bit by bit until it could count. And they forgot the name.

It works perfectly. We saw in chapter 4 that the name doesn't matter. But I was happy when I saw it. The people who make OVOS do it **precisely like you and me.**

## Then go to the end

What does it end up doing? Down near the bottom, it says:

```python read
            for n in range(1, number + 1):
                if not self.active_sessions[sess.session_id]:
                    self.log.debug("Counting aborted")
                    return
                self.speak_n(n, lang=sess.lang, short_scale=short_scale, ordinals=ordinal)
                time.sleep(1)
```

*You can read that.* Try, before you go on.

- `for n in range(1, number + 1)`: from one up to the number. `+ 1`, because it stops *before*. There's the one-off from chapter 9, and they've remembered it.
- `if not self.active_sessions[…]`: a note in the pocket. *Am I still supposed to be counting?*
- `return`: if not, stop here.
- `self.speak_n(…)`: one of its own rooms. It says the number.
- `time.sleep(1)`: wait a second.

So: *count, but look in your pocket before each number to see whether somebody's said stop.* It's clever, and it's five lines. What's `short_scale`? No idea. It's something to do with big numbers. I can leave it alone.

**That's the most important thing about reading other people's code: you don't have to understand it all.** Find what you came for.

## And the one that never stops

A bit above it is the other one:

```python read
            n = 1
            while True:
                if not self.active_sessions[sess.session_id]:
                    self.log.debug("Counting aborted")
                    return
                self.speak_n(n, …)
                time.sleep(1)
                n += 1
```

`while True`. *As long as yes is yes.* It's precisely the kind I warned you against! What makes it stop? Point at the line.

(It's `return`. And what makes it get *there*? Somebody saying *stop*.)

What can you say to get this one? Have a look in `cat locale/en-US/count_to_n.intent`. And then you'd better know how to make it stop.

## Change something

I think it counts too fast. Let's give it more time to think.

```text terminal
nano __init__.py
```

The last `time.sleep(1)` in the file. Change it to `3`. Ctrl+S, Ctrl+X.

```text terminal
emkay skills reload ovos-skill-count.openvoiceos
ovos-say-to "count to three"
```

*One.* …… *Two.* …… *Three.*

You've just changed a program that somebody you've never met has made, and it's doing what you wanted.

What did you change? It's kept an eye on you:

```text terminal
$ emkay diff
-                time.sleep(1)
+                time.sleep(3)
```

A line with a minus is what was there. One with a plus is what's there now. Remember what that looks like. It's how programmers all over the world show each other what they've done.

And if you'd like the old one back:

```text terminal
emkay reset ovos-skill-count.openvoiceos
```

## A method

When you open something you don't know:

1. **What's it called, and what does it say it can do?** Read its `README`, if there is one.
2. **Find the `@`s.** Those are the doors.
3. **Look at the sentences** in the `.intent` file. That's what people say to it.
4. **Go to the end of the room.** What does it end up saying or doing?
5. **Work backwards**, until you know enough. Then stop.
6. **Change one small thing.** Did you guess right?

:::break Go visiting
Choose one from this list, and find the line that says the *first* thing you hear:

```text terminal
ls /opt/emkay/skills
```

The small ones are the best to begin with. Go into one with `cd`, and `wc -l __init__.py` tells you how long it is.

Was there something you'd have done differently? A name that was wrong? Something it says that sounds odd? **Write it down.** We'll need it in the next chapter.
:::

## Look it up

[ovos-skill-count](https://github.com/OpenVoiceOS/ovos-skill-count) ·
[Changing a skill, in the manual](https://emkay.ai/manual/16-terminal.html#changing-a-skill) ·
[OVOS Atlas: a map of who's connected to what](https://emkay.ai/atlas/)
