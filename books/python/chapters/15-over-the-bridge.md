# 15. Over the bridge

Here's the cake skill again. It's grown a bit. You can get it with `bash ~/scripts/15-tin.sh`.

```python read
import random

from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    def initialize(self):
        self.tin = self.settings.get("tin", ["carrot cake", "chocolate cake", "apple pie"])

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        if self.tin:
            self.speak("There is " + " and ".join(self.tin) + ".")
        else:
            self.speak("The tin is empty.")

    @intent_handler("eat.intent")
    def handle_eat(self, message):
        if not self.tin:
            self.speak("There is nothing left to eat.")
            return
        cake = random.choice(self.tin)
        self.tin.remove(cake)
        self.settings["tin"] = list(self.tin)
        self.speak(f"You ate the {cake}.")

    @intent_handler("bake.intent")
    def handle_bake(self, message):
        cake = message.data["cake"]
        self.tin.append(cake)
        self.settings["tin"] = list(self.tin)
        self.speak(f"Now there is {cake} in the tin.")
```

**Read it.** Take your time. There's nothing in there that you haven't seen.

If you can do that, then you've got over the bridge. It was that that was the other side.

:::try
```text terminal
bash ~/scripts/15-tin.sh
```

It says: *Is there any cake left? Give me some cake. I have baked a lemon cake. What is in the cake tin?*

Go on by yourself, until the tin's empty.
:::

## The one that got me

I promised that something would come back and bite me. It's this line:

```python read
        self.settings["tin"] = list(self.tin)
```

At first, I'd written:

```python read
        self.settings["tin"] = self.tin
```

It's shorter, and it looks right. It *worked*, as well. I ate all the cakes, one at a time, and it said *The tin is empty*. Then I started the skill again. *There is carrot cake and chocolate cake.*

They'd come back!

It took me a while. `self.settings["tin"] = self.tin` doesn't make a new list. It puts **one more name on the same one**. (Did you try that thing with *mine* and *yours* in chapter 6?) So when I took a cake out of the tin, it disappeared from the settings too, *at the same moment*. When I then said *save this!*, the settings compared the old with the new and saw that they were the same. *Nothing's changed,* they thought. *There's nothing to save.*

`list(self.tin)` makes a **copy**. Then there are two, and one can see that they're different.

I'm telling you this for two reasons. One is that you'll run into it some day. The other is that this was in a book for beginners, written by somebody who ought to know better, and he found it because he **tried it**, and not because he was clever.

## What you know now

You can open a skill and find the door. You know what's in the box, and what to do when it isn't what you thought. You can read a letter that's written upside down. You've changed something that somebody else made.

And you've seen most of the errors that you're going to make over the next year.

There's a lot of Python you *don't* know. There's something called generators, there's `async`, there's inheritance in seven layers. You don't need it before you need it. When you do, you'll be holding something that you want to get working, and that's the only way anybody has ever learned it.

## Three bridges

**You'd like to make something of your own.** Start with a sentence that you'd like to be able to say out loud. Not with the code: with the sentence. [A Guide to the OVOS Universe](https://emkay.ai/ovos-guide/universe/) takes you from there, one part at a time.

**You'd like to make it better at talking.** The cake skill says *There is carrot cake and chocolate cake and apple pie*. You'd never say that yourself. And if you bake *some brownies*, it says ***there is brownies***. That's got its own book: [What Did I Just Say?](https://emkay.ai/ovos-guide/sentences/)

**You found something in somebody else's.** You wrote it down in the last chapter. A word that was spelt wrong, an odd answer, a room with the wrong name. You know where it is, and you know how it should be.

So tell them! There's a way of doing that, and it isn't half as frightening as it looks. You already know what a `-` and a `+` in front of a line mean. That's nearly all there is to it.

[**Your First Pull Request**](https://emkay.ai/ovos-guide/pull-request/) begins just where this one stops.

:::break The last one
The tin's got at least three things wrong with it. I know about these:

- *I have baked some brownies* → *Now there is brownies in the tin.*
- You can bake the same cake twice. Is that a mistake?
- You can't *ask* for a particular cake: *give me the apple pie*.

Choose one, and mend it. There's no answer at the back of the book.

And when it works: **show it to somebody.** Get them to say something to it that you hadn't thought of. They'll break it in ten seconds. Then you're really off.
:::

## Look it up

[A Guide to the OVOS Universe](https://emkay.ai/ovos-guide/universe/) ·
[Your First Pull Request](https://emkay.ai/ovos-guide/pull-request/) ·
[Python's own tutorial](https://docs.python.org/3/tutorial/)
