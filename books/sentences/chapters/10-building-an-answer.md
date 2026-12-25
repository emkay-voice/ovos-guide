# 10. Building an answer

So there we stand, with a wish and a time, and somebody waiting for us to say something.

The answer must come from somewhere. Nobody has written it down beforehand, because nobody knew what you were going to ask. And yet the computer can't just *think of* a sentence, as you do.

What it has is this:

```
Your {kind} is set for {begin}, in {remaining}.
```

It's the form from chapter 4 again. Only now we are the ones to fill it in.

## Filling in

`{kind}` is what you asked for: *alarm*. `{begin}` is when. `{remaining}` is how long there is to go. Put them in, and out comes:

> Your **alarm** is set for **tuesday, the twenty-ninth at two o'clock**, in **three days sixteen hours**.

It's a bit stiff, but it's a sentence. And the really clever thing is that the line is in a file of its own, one for each language. A Norwegian can write the Norwegian one without knowing the first thing about programming:

```
{kind} er stilt til {begin}, om {remaining}.
```

If you want an assistant that doesn't sound like a machine, there can be several lines in the file, and it picks a different one each time. *Certainly. Of course. Right you are.* People do that without thinking. If somebody answered you with *exactly* the same words every time, you'd begin to wonder if they were quite well.

:::word template
A sentence with holes in it, ready to be filled. In OVOS, the files with them are called *dialogs*. A good template makes sense **whatever** you put in the holes. You're about to see how hard that is.
:::

## When the hole doesn't fit

Here's the same answer, built from the same middle, in some of the languages OVOS speaks. (The machine from chapter 1 can do it as well. Try it!)

<!-- asked: answers -->
|  | *Set an alarm for Tuesday at two* |
|---|---|
| English | Your alarm is set for tuesday, the twenty-ninth at two o'clock, in three days sixteen hours. |
| Danish | Din alarm er indstillet til tirsdag, den ni og tyvende klokken to, i tre dage seksten timer. |
| Norwegian | alarm er stilt til tirsdag den tjueniende klokka to, om tre dager seksten timer. |
| Swedish | Din larm är inställd på tisdag, den tjugonionde klockan två, i tre dagar sexton timmar. |
| German | wecker wurde erstellt für Dienstag, neunundzwanzigster um zwei Uhr, in drei Tage sechzehn Stunden. |
| Dutch | Je wekker is ingesteld op dinsdag, negenentwintig december om twee uur, over drie dagen zestien uren. |
| Spanish | Tu alarma está puesto para martes, veintinueve a las dos en punto, en tres días dieciséis horas. |
<!-- /asked -->

Do you know one of them? Then read it out loud. Does it hurt anywhere? It ought to.

**Spanish.** *Tu alarma está puesto.* An alarm is a *she* in Spanish. It should be ***puesta***. But the person who wrote the line couldn't know what would be put in the hole! With *temporizador*, which is a *he*, it's perfectly right.

**Swedish.** *Din larm.* It should be *ditt larm*, for the same reason.

**German.** *In drei Tage.* After *in*, it must be *Tagen*. The three days came from a program that counts days, and it had no idea that there was an *in* in front.

In English you never notice any of this. *Your alarm, your timer, your reminder.* *In three days, for three days.* English words don't care who they stand next to. So if the one who invents the form is English, he won't leave room for it, and won't understand why the Spaniards are complaining.

That's what's wrong with a sentence full of holes: the words around a hole can't see what is in it. And in most of the languages in the world, they need to.

## A very small word

Then there's the **Danish** one. *Din alarm er indstillet til …, i tre dage.*

A Dane understands it. But what it says is that the alarm will go on **for** three days.

The English *in* is two different words in Danish. *In the kitchen* is *i køkkenet*. *In three days* is **om** *tre dage*. Somebody, or something, looked at the English line, and saw *in*, and wrote *i*. The Norwegians, next door, got it right.

I've had my hands on that very line. One day last summer I mended the word **right beside it**, sent my correction in, and was pleased with myself. I never saw it. I was looking for something else.

(You can read what happened next in [Your First Pull Request](https://emkay.ai/ovos-guide/pull-request/).)

:::break
There's something else in the Danish answer that's rather nice. Do it for a **timer** instead of an alarm:

> Din **timer** er indstillet til tirsdag …, i tre dage seksten **timer**.

*Timer* is Danish for *hours*. It's also Danish for *timer*. The same word, twice in one sentence, about two different things. Nobody planned it. It's just what comes out, when words are put into holes by somebody who can't read them.
:::

## The riddle

Can you write *one* line, with one hole in it, that's right for all of these?

- 1 egg
- 2 eggs
- 0 eggs

*You have {number} eggs* is wrong for one of them. What will you do?

## Look it up

[More than one language, in the big book](https://emkay.ai/ovos-guide/universe/06-more-than-one-language.html) ·
[The timer skill's Spanish answers](https://github.com/OpenVoiceOS/ovos-skill-alerts/tree/dev/locale/es-ES/dialog) ·
[The sentence machine](https://emkay.ai/ovos-guide/sentences/machine.html)
