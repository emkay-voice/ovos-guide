# 8. If there is cake

Up to now, the skill's said that there's cake whatever happens. That's a lie, and everybody knows it.

```python skill
        cakes = 3
        if cakes > 0:
            self.speak("There is cake.")
        else:
            self.speak("There is no cake.")
```

You know this one already. It's the *if* block. Colon at the end, and what belongs to it is pushed in.

If there are more than two ways it can go, there's a word that's been squashed: `elif`. *Else, if.*

```python skill
        hour = datetime.now().hour
        if hour < 10:
            self.speak("Cake for breakfast?")
        elif hour < 17:
            self.speak("There is cake.")
        else:
            self.speak("Not so close to bedtime.")
```

(And `from datetime import datetime` at the top. That's not a typing mistake: it's a thing called *datetime*, in a drawer called *datetime*.)

It goes **from the top**, and takes the first one that's true. The rest are skipped. At nine o'clock, `hour < 17` is true too, but it never gets that far.

So the order matters. What would happen if you swapped the first two round?

:::blocks
It's the one called *if … do*, under **If**. If you'd like *else* or *else if*, then press the small cogwheel on it. In Python you just write another line.
:::

## What you can ask

| | |
|---|---|
| `cakes == 3` | is it 3? (two of them!) |
| `cakes != 3` | is it anything but 3? |
| `cakes > 3`, `cakes >= 3` | more than; at least |
| `"carrot" in kinds` | is it in the list? |
| `"cake" in sentence` | is the word in the text? |
| `not …` | the other way round |
| `… and …`, `… or …` | both; at least one of them |

It reads nearly like English. That's why it's so easy to get it wrong. Look here:

## The one that sounds right

```python skill
        kind = "carrot"
        if kind == "chocolate" or "vanilla":
            self.speak("My favourite.")
        else:
            self.speak("No thank you.")
```

*If the kind is chocolate or vanilla.* You'd say that. Anybody would understand it.

It's carrot cake. It says ***My favourite.*** It says that to everything. You can give it liver paste.

Python reads it like this: *is kind equal to "chocolate"?* No. ***Or:*** *is "vanilla"?* Is vanilla *what*? Well, it's something. It isn't nothing. So that's a yes.

There's no error message. It's perfectly good Python, it just doesn't mean what you meant. This is how you say it:

```python skill
        if kind in ["chocolate", "vanilla"]:
```

I read that one aloud to myself: *if the kind is **in** this list*. Then it's right in both languages.

:::word true and false
`True` and `False`, with capital letters. They're the only two answers there are in an `if`. But Python also has an opinion on everything else: `0`, `""`, `[]` and `None` count as no. **Everything else counts as yes.** Including `"no"`.
:::

:::try
Here's the one that says *My favourite* to everything:

```text terminal
bash ~/scripts/08-if.sh
```

Open it, and mend the `if` line. Then try `kind = "vanilla"` as well. Was it right both times?
:::

## Empty is no

That last bit's rather handy, though:

```python skill
        cakes = ["carrot", "chocolate"]
        if cakes:
            self.speak("There is cake.")
        else:
            self.speak("The tin is empty.")
```

*If cakes.* If there's anything in it. You'll see that everywhere, once you've noticed it.

## Three isn't more than two

```python skill
        cakes = "3"
        if cakes > 2:
```

```text says
'>' not supported between instances of 'str' and 'int'
```

You can translate that one by yourself now, can't you? `str` is text and `int` is a number. *I can't tell you if a word is bigger than a number.* What's in the box? (Chapter 6.)

And text is fussy about capital letters. `"Cake" == "cake"` is `False`. When it comes from somebody who's *speaking*, that isn't usually a problem, since what's been heard is mostly in small letters. When it comes from a file or a web page, use `.lower()` on both sides.

:::break The bouncer
Make the skill so that it only gives out cake under certain conditions. You decide. Here are some to choose from:

- only at weekends (`datetime.now().weekday()` is 0 for Monday, and 6 for Sunday)
- only if you say *please* (`"please" in message.data["utterance"]`)
- both

And now the difficult part: what does it say when the answer's no? You can be right in many ways. Some of them are nicer than others.
:::

## Look it up

[if, elif and else](https://docs.python.org/3/tutorial/controlflow.html#if-statements) ·
[What counts as no](https://docs.python.org/3/library/stdtypes.html#truth-value-testing) ·
[Emkay asks you, in the mini-nerds' book](https://emkay.ai/ovos-guide/mini/04-emkay-asks-you.html)
