# 7. When nobody understood

> where did i put my keys

Seventeen questions have been asked now. Nobody was sure, nobody had the words, nobody guessed, and nobody knew anything about it.

There's a last chance. It's called **fallback**, and what it says is: *would anybody like to have a go anyway?*

## The volunteers

A fallback skill doesn't have any sentences. It gets to see the ones that nobody wanted, and for each of them it's asked:

```python
def can_answer(self, message):
    return any("keys" in u for u in message.data["utterances"])
```

*Is there something about keys in it?* If so, it takes it:

```python
@fallback_handler(priority=50)
def handle_keys(self, message):
    self.speak("In the fridge. It's always the fridge.")
    return True
```

```
  you:   where did i put my keys
  Emkay: In the fridge. It's always the fridge.
```

That's good for when you know what it's **about**, but can't list all the ways that people might say it.

## The number

It says `priority=50`. If there are several volunteers, then the one with the **lowest** number is asked first. But the number does something else as well, and that's where people fall in. It decides **where in the queue you stand**:

| Number | Your place in Emkay's queue |
|---|---|
| up to 5 | number **9**: before keywords, before common query, before nearly everybody |
| 6 to 90 | number **18** |
| 91 and up | number **19**, right at the back |

*Fallback* sounds like something that comes last. But there's a door right up at the front, and all it takes to get in is a small number.

## The case

Somebody new is moving in. It's called `knowall`, and it's got an answer to everything:

```python
def can_answer(self, message):
    return True

@fallback_handler(priority=4)
def handle_anything(self, message):
    self.speak("Forty-two.")
    return True
```

```
bash ~/scripts/07-keys.sh
```

```
  you:   where did i put my keys
  Emkay: In the fridge. It's always the fridge.

▶ And now the know-all moves in

  you:   what time is it
  Emkay: It is eight minutes past one in the afternoon
  you:   where did i put my keys
  Emkay: Forty-two.
  you:   who was ada lovelace
  Emkay: Forty-two.
```

:::break Forty-two
Why does the clock still work, but not Ada Lovelace?

And what's the smallest thing you can do so that everybody can live together again? The know-all's allowed to stay.
:::

The clock's at number **7**. The know-all's at number **9**. Ada Lovelace doesn't come until number **16**, and the keys at **18**. So the know-all has cut the queue in two, and everybody who's behind it has disappeared. They're still there. They still work. **They just aren't asked any more.**

You'd see it like this at home: you install something new and funny, and three days later somebody says that *the encyclopedia's stopped working*. Nobody thinks of the new one. It doesn't show up as a fault anywhere.

The smallest thing you can do is change one number. I gave it 95:

```
  you:   where did i put my keys
  Emkay: In the fridge. It's always the fridge.
  you:   is there a monster in the fridge
  Emkay: Forty-two.
```

Now it only gets what nobody else wants. That's a perfectly good job for somebody who's got an answer to everything.

## The big know-all

I made that one up. But there's a real one, and you may have thought of it already.

Some people put a **language model** in their assistant, one of the kind you can chat with. It's got an answer to everything too, and it's *much* better than forty-two. And it stands at exactly the same place. It should never be asked:

- what time it is. It doesn't know, and it'll say something anyway.
- to turn off the light. It can't, and it may say that it has.
- something that the encyclopedia knows, in ten milliseconds, without asking anybody.

But *I'm bored, what shall I do?* or *tell me something about cows that I didn't know*? There's nobody better.

So put it **at the back**. Not because it's bad, but because it never says no. **Somebody who never says no can only stand at the end of a queue.**

## The art of not knowing

And if there's really nobody? Then the last one comes. In Emkay, it's the one that says *I'm sorry, I don't understand* in a great many ways.

It isn't a failure. I think it's one of the most important skills in there. An assistant that says *I don't know* is one you can believe when it says something else.

:::hood
If a skill has a silly number and you can't change it, you can overrule it in `mycroft.conf`, under `skills` and `fallbacks`: there's something called `fallback_priorities`, where you write the skill's name and the number *you* think it should have. It's your house.
:::

## Look it up

[Fallbacks, in the manual](https://openvoiceos.github.io/beta-technical-manual/fallbacks/) ·
[The three places in the queue](https://openvoiceos.github.io/beta-technical-manual/fallback-pipeline/) ·
[Language models, in the big book](https://emkay.ai/ovos-guide/universe/17-language-models.html) ·
[FALLBACK-1, the specification](https://github.com/OpenVoiceOS/architecture/blob/dev/fallback.md)
