# 11. Back into words

Deep down in the machine it says `2026-12-29T19:30`. You can't say that to anybody.

So the numbers have to become words again. It's chapter 5, 6 and 7, the other way round. You'd think it would be easier, because now *we* are the ones who choose.

It is, a bit. When you listen, you have to understand everything anybody might say. When you speak, you only need to know **one** way of saying it. But it has to be the right one.

<!-- asked: back -->
|  | Tuesday, 14:00 | 19:30 | 90 minutes |
|---|---|---|---|
| English | tuesday, the twenty-ninth at two o'clock | half past seven | one hour thirty minutes |
| Danish | tirsdag, den ni og tyvende klokken to | halv otte | en time tredive minuter |
| German | Dienstag, neunundzwanzigster um zwei Uhr | halb acht | eine Stunde dreißig Minuten |
| Dutch | dinsdag, negenentwintig december om twee uur | halfacht | één uur dertig minuten |
| French | mardi vingt-neuf deux heures | sept heures et demie | une heure trente minutes |
| Spanish | martes, veintinueve a las dos en punto | las siete y media | una hora treinta minutos |
| Basque | asteartea, hogeita bederatzia ordu bietan puntuan | zazpi eta erdiak | bat ordu hogeita hamar minutu |
| Finnish | tiistai kahdeskymmenesyhdeksäs kello kaksi | kello seitsemän kolmekymmentä | yksi tunti kolmekymmentä minuuttia |
<!-- /asked -->

Look at the middle column. The Danes, the Germans and the Dutch are on their way to eight. The French say seven and a half. The Finns just read out the numbers.

## One egg, two eggs

The riddle from the last chapter was about eggs. Here it is with minutes:

<!-- asked: one-two -->
|  | 1 | 2 | 30 |
|---|---|---|---|
| English | one minute | two minutes | thirty minutes |
| Danish | et minut | to minuter | tredive minuter |
| German | eine Minute | zwei Minuten | dreißig Minuten |
| Spanish | un minuto | dos minutos | treinta minutos |
| Finnish | yksi minuutti | kaksi minuuttia | kolmekymmentä minuuttia |
| Polish | jedna minuta | dwa minuty | trzydzieści minuty |
<!-- /asked -->

English has two forms, one for *one*, and one for all the rest. Danish and German do the same. In Finnish, the word after a number looks different from the word alone. And in Polish it's quite another story: there's one form for 1, one for 2, 3 and 4, and one for 5 and upwards. Except for 22, 23 and 24. (They're like 2, 3 and 4.)

So *thirty minutes* in Polish shouldn't be the same as *two minutes*. Look at the table. It is.

A small rule, *add an s if there's more than one*, was good enough for whoever wrote the first version. It was somebody who spoke English.

## Does it understand itself?

Here's a question I'm surprised I hadn't thought of before. OVOS has one program that *reads* times, and another one that *writes* them. They were made by different people, at different times. So what happens if you let the first one read what the second one wrote?

It ought to be easy! They're the same assistant. It's like asking somebody to read their own handwriting.

<!-- asked: itself -->
|  | Understood | What it said, and didn't know |
|---|---|---|
| English | 16 of 17 | *two thousand, twenty six* |
| Danish | 13 of 17 | *to minuter*, *tredive minuter*, *en time tredive minuter*, *tirsdag, den ni og tyvende klokken to* |
| Norwegian | 17 of 17 | – |
| Swedish | 17 of 17 | – |
| German | 17 of 17 | – |
| Dutch | 16 of 17 | *halfacht* |
| French | 16 of 17 | *mardi vingt-neuf deux heures* |
| Spanish | 16 of 17 | *martes, veintinueve a las dos en punto* |
| Finnish | 14 of 17 | *kello seitsemän kolmekymmentä*, *kello seitsemän neljäkymmentäviisi*, *kello seitsemän viisitoista* |
| Polish | 16 of 17 | *wtorek, dwudziesty dziewiąty, czternasta* |
<!-- /asked -->

Nearly. But look at Danish. It says *tredive minuter*, and when it hears *tredive minuter*, it has **no idea** what that is.

I'm a Dane, and I saw it at once: the word is *minu**tt**er*. There's a *t* missing. In the program that reads, somebody has spelt it properly. In the one that writes, they haven't. Both had been there for a long time. As long as nobody put them side by side, nobody noticed.

I like that way of looking for mistakes. You don't need to know the answer beforehand. You just ask the same question twice, in two different ways, and see if you get the same.

:::try
If you have Python, you can test your own language:

```
pip install --pre ovos-sentence
ovos-sentence --itself sv-SE
```

If there's a ✗, you've found something that perhaps nobody else in the world knows about. In [another book](https://emkay.ai/ovos-guide/pull-request/), you can see what to do with it.
:::

## How exactly?

There's one more thing the machine has to decide, and there's no rule for it at all.

It knows that there are 3 days, 15 hours, 58 minutes and 12 seconds left. What should it *say*?

If it says all of it, you'll fall asleep. If it says *three days*, you might miss the train. If the alarm is in ten minutes, the minutes matter. If it's in ten days, they don't. A friend would say *in nearly four days*, and nobody has ever taught her when to say *nearly*.

:::break
Let somebody ask you what time it is, ten times in one day. Write down what you *said*, and what the clock *showed*.

I bet you were wrong every time. *About ten.* *Just gone three.* *Nearly time to eat.* You weren't lying. You gave them what they needed.
:::

## The riddle

The clock shows 10:00:01. Somebody asks what time it is. You say *ten o'clock*, and that's not true.

At what time will it begin to matter?

## Look it up

[ovos-sentence, which can ask a language to read itself](https://github.com/emkay-voice/ovos-sentence) ·
[Dates and times in the manual](https://openvoiceos.github.io/beta-technical-manual/date-parser/)
