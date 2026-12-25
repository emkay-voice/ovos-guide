# 3. In the middle of something

> tell me a knock knock joke

*Knock knock!*

> is there a monster in the fridge

*Orange.*

I promised you that one in chapter 1, and there it is. I'd forgotten that I was in the middle of a joke. Emkay hadn't. It said *knock knock*, and then **the next thing I said** was *who's there*. It had to be. That's how the joke goes.

```
$ xray "is there a monster in the fridge"
    0.07s  🎯 ovos-skill-knockknock.emkay-voice → converse.get_response  (ovos-converse-pipeline-plugin)
    0.62s  🗣 “Orange”
```

It's number four in the queue: **converse**. And look how quick it was. It didn't look at the words at all. Nobody needed to know what a fridge is.

## Two ways of having the floor

There are two ways a skill can be *in the middle of something*, and it's worth knowing them apart.

**"I've asked, and I'm waiting."** The skill has asked a question, and stops right there until you've answered. That's `get_response`. The next sentence belongs to it, whatever it is. That was the joke.

**"I'd like a look first."** The skill's been busy lately. So every time you say something, it's asked, before the ordinary queue: *is this one for you?* It can say yes, or it can say no, and then the sentence goes on. That's `converse`.

The first is a firm grip. The second is a hand on your shoulder. And they let go by themselves after a while: if nobody's talked to the skill for five minutes, it isn't asked any more.

:::word converse
A skill's right to look at a sentence before the others. It has two halves. `can_converse` is asked: *do you want this?* And only if it says yes, `converse` gets the sentence and does something with it.
:::

## The case

This skill packs your suitcase:

```
bash ~/scripts/03-suitcase.sh
```

```
  you:   help me pack
  Emkay: The suitcase is open. What goes in first?
  you:   my swimming trunks
  Emkay: my swimming trunks. It is in. What more?
  you:   what time is it
  Emkay: what time is it. It is in. What more?
  you:   that is all
  Emkay: Closed. You have packed my swimming trunks, what time is it.
```

I laughed quite a lot at that. But somebody standing with a taxi at the door wouldn't have.

:::break Let the clock through
The bit that decides looks like this:

```python
def can_converse(self, message):
    """Is this one for me?"""
    return self.case is not None
```

*Is the suitcase open? Then it's for me.* That's all it asks.

How would **you** hear the difference between something that goes in a suitcase, and something that's for somebody else?
:::

You don't need to be clever. I made a small list of words, `question.voc`, with *what, when, who, where* and *how*, one on each line. And then:

```python
def can_converse(self, message):
    """Is this one for me?"""
    said = message.data["utterances"][0]
    return self.case is not None and not self.voc_match(said, "question")
```

```
  you:   my swimming trunks
  Emkay: my swimming trunks. It is in. What more?
  you:   what time is it
  Emkay: It is eight minutes to one in the afternoon
  you:   that is all
  Emkay: Closed. You have packed my swimming trunks.
```

It let go for a moment, and the suitcase was still open when I came back. That's exactly how a person would do it.

So it's solved, isn't it? Then I said:

> a book about when the war ended

And the clock said that it couldn't understand which date I was asking about. There's a *when* in the middle.

You can fix that as well. (Only look at the **first** word.) Then somebody comes along who says *what about my toothbrush*. There's no end to it. You'll never find a rule that's always right. You're looking for one that's **wrong in a way people can live with.**

## The one that wouldn't close

There's one more fault in the suitcase, and it's a worse one. I found it by accident.

> help me pack
>
> stop
>
> what time is it

```
    0.17s  🎯 ovos-skill-suitcase.guide → stop  (ovos-stop-pipeline-plugin)
    …
    0.05s  🗣 “what time is it. It is in. What more?”
```

I *said* stop. The stop even got there: it was the suitcase's turn, and the suitcase was told. But nobody had written what it should do about it. So it nodded, and kept its suitcase open.

Imagine that at home, with somebody who's never seen a line of code. They say *stop*. It keeps talking about luggage. They say *stop* louder. In the end, they pull the plug.

It isn't much, and you've seen it in chapter 2:

```python
def can_stop(self, message):
    return self.case is not None

def stop(self):
    self.case = None
    return True
```

Then I tried again: *help me pack. Stop. What time is it?* And I got to know what time it was.

:::hood A rule I've stuck on the wall
If a skill can **get hold of** the next sentence, it must be able to **let go** in four ways: when it's done, when you say *stop*, when you talk about something quite different, and when you just walk away.

Try all four, every time. The last one's the easiest to forget, because you never walk away from your own skill.
:::

:::try
Find something in [Emkay](https://app.emkay.ai) that asks you something: a joke, a quiz, a game of ludo. Then ask about the weather in the middle of it. Then say *stop*. Then just go and make a cup of tea, and come back.

How many of the four can it do?
:::

## Look it up

[Conversations, in the big book](https://emkay.ai/ovos-guide/universe/08-conversations.html) ·
[Converse, in the manual](https://openvoiceos.github.io/beta-technical-manual/converse/) ·
[CONVERSE-1, the specification](https://github.com/OpenVoiceOS/architecture/blob/dev/converse.md)
