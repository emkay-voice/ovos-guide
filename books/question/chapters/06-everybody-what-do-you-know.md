# 6. Everybody, what do you know?

> how tall is the eiffel tower

This is a different kind of question. It isn't asking anybody to *do* something. And there may well be several who know.

So far, the rule has been that the first one who says yes gets it. Here, that's a bad rule. If I ask a classroom how tall the Eiffel Tower is, I don't want an answer from the one who's quickest with his hand up. I want it from the one who **knows**.

So at number seventeen, the game changes. Now it isn't *who's first?* It's *who's best?*

## Everybody at once

**Common query** calls out to the whole room: *does anybody know anything about this?* Everyone who might gets a moment to look. They each write their answer on a slip of paper, with a number for how sure they are. And when time's up, the best slip gets read aloud.

A skill that wants to be in on it can do with this:

```python
from ovos_workshop.decorators import common_query

@common_query()
def answer(self, phrase, lang):
    if "eiffel tower" in phrase.lower():
        return "The Eiffel Tower is 330 metres tall.", 0.8
```

An answer, and a number. If you don't know, you don't return anything. Nobody minds.

:::word common query
The part of the queue where everybody's asked at the same time, and the best answer wins. It's for questions about **the world**. For things that have to be *done*, the ordinary queue is better.
:::

## The case

I've made two skills for you. One of them's called `tower`, and you've just seen all of it. The other one's called `boaster`:

```
bash ~/scripts/06-tower.sh
```

```
💬 “how tall is the eiffel tower”  en-US
    1.07s  📥 ovos-skill-tower.guide: The Eiffel Tower is 330 metres tall.
    1.08s  📥 ovos-skill-boaster.guide: About as tall as a cow, I'd say.
    6.36s  🎯 ovos-skill-boaster.guide  (ovos-common-query-pipeline-plugin)
    6.36s  🗣 “About as tall as a cow, I'd say.”
```

You can see both slips there, with the 📥. And it's the cow that wins.

:::break The cow
Look in `~/boaster/ovos_skill_boaster/__init__.py`. Why did it win?

And then the hard one. Who in the whole system could have found out that it was wrong?
:::

It said **0.95**. The other one said 0.8. That's all.

And nobody could have found out. There isn't anyone up at the front who knows how tall a tower is. If there was, we needn't have asked. The number is **the only thing they've got to go by**, and it's the skill itself that writes it.

So it's built on trust. If you make a skill that always says 0.95, you win every time, and before long nobody will want you in the house. The number isn't there to help you win. It's there so that you can **lose** when somebody else knows better.

| Number | It means |
|---|---|
| under 0.5 | *don't bother* (and then it isn't even looked at) |
| 0.5–0.7 | *I found something that looks right* |
| 0.7–0.9 | *I know about this* |
| over 0.9 | *I'd bet my bicycle* |

I turned the boaster down to 0.6, and asked again:

```
    6.22s  🗣 “The Eiffel Tower is 330 metres tall.”
```

(I found another fault along the way. It said at the bottom that the *tower* had taken the question, while it was the cow that spoke. `xray` had written down the first one who **offered**, and not the one that was **chosen**. I've mended it. Even the one who's keeping an eye on the others can have it wrong.)

## The slow one in the class

Take a look at the times. Both slips had been handed in after one second. The answer came after **six**.

What was it waiting for? For somebody who'd said *hang on, I'm looking* and hadn't come back. That day it was the one who asks on the internet. It *might* have had something better. So everybody sat there with their slips and waited, until the teacher said *time's up*.

That's how it has to be, if you want the best and not the first. But six seconds is a long time in a kitchen. So there's something to think about, if you make a skill like that yourself: *do I know at once whether I've got something?* Then say so at once. And if you've got to go out and look, then think about whether it's worth keeping everybody waiting.

And there's one more thing they can't get back. **All of them have heard the question.** Also the one who goes out and asks others. For a long time, if you asked Emkay who Ada Lovelace was, it had the answer lying at home, but the question went past Wikipedia as well. I found that out while I was writing [the house book](https://emkay.ai/ovos-guide/house/04-asking-the-neighbours.html).

You can do something about both at once, with what you know by now. Give the one who's got it at home a place of its own, **just in front** of common query. If it has exactly the thing you ask about, it answers, and then nobody else is asked, nobody has to wait, and nothing leaves the house.

That's what we did. It's number sixteen in the queue in chapter 1. It wasn't there when I began on this book.

:::try
Ask about something that nobody knows, and look at the time: *who is the strongest man in my street*. Then ask about something that's in the small encyclopedia: *tell me about dogs*.

Who had something? Who won? And how long did it take to find out that **nobody** knew?
:::

## Look it up

[Common query, in the manual](https://openvoiceos.github.io/beta-technical-manual/common-query/) ·
[COMMON-QUERY-1, the specification](https://github.com/OpenVoiceOS/architecture/blob/dev/common-query.md) ·
[When nobody understood, in the big book](https://emkay.ai/ovos-guide/universe/09-when-nobody-understood.html)
