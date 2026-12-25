# 4. The exact ones

> what is the area of a circle

*I don't know a country called a circle.*

That's one of the best answers I've ever had from a machine. It's polite. It's quite true. And you can hear *exactly* what's gone on inside, if you know how to listen.

```
$ xray "what is the area of a circle"
    0.09s  🎯 ovos-skill-geography.emkay-voice → area_of  (ovos-padatious-pipeline-plugin)
    0.10s  🗣 “I don't know a country called a circle”
```

The geography skill has a sentence that's something like *what is the area of {country}*. Along comes *what is the area of a circle*. It fits! Word for word, with *a circle* in the hole. So it was sure, and it was quick, and it was wrong.

(The best bit is that there *is* somebody in there who knows about circles. It's called the geometry skill, and it would like to know the radius first. It never got asked.)

This chapter is about those who are **sure**.

## Padatious: like the ones you gave me

You've met it a few times now, in the brackets at the end of the line. **Padatious** gets a handful of sentences from every skill, and learns what they look like. Then it's asked about a new one, and says how much it looks like the ones it knows, from 0 to 1.

At number seven in the queue, it has to be **0.95** sure. That's nearly *word for word*. Here are two sentences for the dice skill from chapter 1, once I'd given it *throw a die for me*:

| | |
|---|---|
| *throw a die for me* | taken at once |
| *throw a die* | *You might have to say that a different way.* |

Just two words fewer. You'd say that it was the same thing. Padatious says that it's a bit less than 0.95.

That's strict. But it has to be, because it's asked before nearly everybody else. If the one at the front of the queue is generous, those behind never get a turn.

:::word slot
The hole in a sentence: `{country}`, `{number}`, `{name}`. What's in it gets lifted out and handed to the skill. The hole doesn't know what's allowed to be in it. It takes a circle just as gladly as Denmark.
:::

## Adapt: the right words

There's another one who's sure, and it works in quite a different way. **Adapt** doesn't look at sentences. It looks for **words**.

Imagine a pizza skill. You say: *it's mine if there's a word for ordering, and a word for pizza.* Then they can come in any order, with anything at all around them:

> listen, that pizza we talked about, could you order it now

Padatious would never have taken that. Adapt is happy: both words are there.

It's the oldest of the lot, from before Mycroft was called OpenVoiceOS, and it's the easiest to understand. You can work out with a pencil what it's going to say. But it's got no idea at all what the *rest* of the sentence means. *In order to stay healthy, never eat pizza* has both of the words in it too.

## Which one shall I take?

| | Padatious | Adapt |
|---|---|---|
| You give it | whole sentences | lists of words |
| It's good when | people say it in a few set ways | the words are odd, and the order isn't important |
| It fails when | somebody puts it differently | the words turn up in something else |
| You can work it out in your head | nearly | yes |

Most people begin with sentences, and that's a good place to begin. Of the forty-odd skills in my Emkay, just three use Adapt.

## Sure is final

There's something about the queue that it took me a long time to understand, and it's what the circle is really about.

When somebody's said *mine*, **it's over**. The skill can't find out afterwards that it was a circle, and say *oh, sorry, carry on with the others*. There's nobody left. They've gone home.

So the geography skill did the only thing it could. It said that it didn't know that country.

That means: **the place to say no is before you say yes.** Not in the skill's code, but in the sentences, in the words, or in `can_converse` and `can_answer`, which are asked *first*. When you write *what is the area of {anything}*, you're promising to answer for everything in the world that has an area.

## The case

:::break The circle that wasn't a country
You've got a skill with `what is the area of {country}`. You'd like the circle to get past you, so that somebody else can have it.

Find two ways. (One's about the sentence. One's about the hole.)
:::

**The sentence:** make it say more about what you know. *How big is {country}*, *what is the area of the country {country}*. It costs you something. There'll be fewer ways of asking.

**The hole:** tell what may go in it. You can put a file beside the sentences, called `country.entity`, with a country on each line. Then Padatious knows what countries look like, and it isn't so sure about circles. I tried it with eight countries in the file: *Denmark* got 1.0, and *a circle* got 0.89. That's under 0.95, so the circle goes on through the queue. (But so did *Finland*, with 0.89. I'd forgotten to write it down. If you make a list, it has to be the whole list.)

And there's a third one, which isn't about your skill at all: somebody makes a skill that *does* know about circles, and has *what is the area of a circle* as a sentence, word for word. Then there are two who are sure. We'll get to that in chapter 8.

:::try
Find other holes that are too big. These are good fun:

```
xray "what is the capital of my shoe"
xray "what is nine times a banana"
```

What did they say? Did it end up with the right one, who then didn't know, or with somebody else? Those are two different faults, and you mend them in two different places.
:::

## Look it up

[Sentences that work, in the big book](https://emkay.ai/ovos-guide/universe/05-a-skill-in-twenty-lines.html) ·
[Padatious, in the manual](https://openvoiceos.github.io/beta-technical-manual/padatious-pipeline/) ·
[Adapt, in the manual](https://openvoiceos.github.io/beta-technical-manual/adapt-pipeline/) ·
[INTENT-1, how sentences are written](https://github.com/OpenVoiceOS/architecture/blob/dev/intent-1.md)
