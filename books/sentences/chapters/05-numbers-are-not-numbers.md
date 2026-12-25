# 5. Numbers are not numbers

You'd think this would be the easy bit.

Words are messy. But 43 is 43! It's the same in Japan and on the moon. So all we need is a list: *one* is 1, *two* is 2, *forty* is 40, *three* is 3. Put *forty* and *three* side by side, add them up, and we're done.

That works very well in English. Now let's go for a little trip.

## The three and the forty

<!-- asked: forty-three -->
|  | They say | Word for word | OVOS reads |
|---|---|---|---|
| English | *forty three* | forty, three | 43 |
| Danish | *treogfyrre* | three-and-forty | 43 |
| German | *dreiundvierzig* | three-and-forty | 43 |
| Swedish | *fyrtiotre* | forty-three, in one breath | 43 |
| French | *quarante-trois* | forty-three | 43 |
| Basque | *berrogeita hiru* | two-twenties-and three | 43 |
<!-- /asked -->

In Denmark, Germany and Holland, they say the *small* number first. *Three-and-forty.* English did, too, not so long ago: in the old nursery rhyme there are *four and twenty* blackbirds baked in a pie.

It doesn't matter much, when you're used to it. Until somebody reads you a telephone number. *Three-and-forty* … you've already written the 3. Now you have to go back and put a 4 in front of it. Every German child has made that mistake.

And the Basques count in twenties. 43 is *two twenties and three*.

## The day a parliament voted about it

Norwegians used to do it like the Danes. *Tre og førti.* Three and forty.

Then the telephone people got tired of it. All those wrong numbers! So in 1949 they asked if something could be done, and in November 1950 the Norwegian parliament, the *Stortinget*, **voted on how to say twenty-three**. From the summer of 1951 it was to be *tjuetre*, twenty-three, tens first, just as you write it. It is
[the only time](https://snl.no/den_nye_tellem%C3%A5ten) they have ever decided by vote how Norwegian should be spoken.

Did it work? Yes, and no. Children learned the new way at school, and today most people use it. But go and talk to somebody's grandfather, and there it is still, more than seventy years later: *tre og førti*. So an assistant that wants to understand Norwegian must know them both.

You can change a law in an afternoon. A sentence takes longer.

## Half the fifth

Now for 97.

<!-- asked: ninety-seven -->
|  | 97 is | Word for word |
|---|---|---|
| English | *ninety seven* | ninety, seven |
| French | *quatre-vingt-dix-sept* | four-twenties-seventeen |
| French in Belgium | *nonante-sept* | ninety-seven |
| Danish | *syvoghalvfems* | seven-and-half-fifth (times twenty) |
| Basque | *laurogeita hamazazpi* | four-twenties-and seventeen |
<!-- /asked -->

The French really do say *four-twenties-seventeen*. In Belgium and Switzerland they speak French as well, but there they got tired of it, and say *nonante*.

And the Danes? Hold on to something. *Halvfems* is short for *halvfemsindstyve*. *Sinde* means *times*, and *tyve* is twenty. And *halvfemte*, half the fifth, is an old way of saying four and a half: four whole ones, and half of the fifth. So ninety is **four and a half times twenty**, and 97 is *seven and half-the-fifth times twenty*.

Hardly any Dane knows this. They just say it. (The other half of it, they do still use: *halvanden* is one and a half. Half the second.)

In 1957 the bank tried to help, and wrote *femti* on the fifty-kroner note, *five tens*, like the neighbours do. Hardly anybody said it. In 2009 [they gave up](https://snl.no/danske_tall), and the note says *halvtreds* again.

:::word parser
A program that goes through a text and finds out how it's built. A *number parser* finds the numbers in it, and turns *syvoghalvfems* into 97. The one in OVOS can do it in a great many languages, and somebody who speaks each of them has had to explain how.
:::

## Together, or apart?

So far, so good. Every language has its own way, and somebody has taught it to the machine. But now look very closely at this:

<!-- asked: apart -->
| Said | Language | OVOS reads |
|---|---|---|
| *treogfyrre* | Danish | 43 |
| *tre og fyrre* | Danish | 3 |
| *dreiundvierzig* | German | 43 |
| *drei und vierzig* | German | 3 |
| *tre og førti* | Norwegian | 43 |
| *fyrtio tre* | Swedish | 43 |
| *et hundrede og tre og fyrre* | Danish | 103 |
<!-- /asked -->

*Treogfyrre* is 43. *Tre og fyrre* is **3**! It's the same sound. The only difference is that somebody has put in two spaces.

It's a mistake, isn't it? I thought so. I'm Danish, so I wrote to the people who make the parser, and asked them to put it right. Then I looked in the code, and found a note. It said, more or less: *this is on purpose*. Because what about this sentence?

> *Det er mellem to og fyrre grader.*
>
> It is between two and forty degrees.

There, *to og fyrre* is **not** 42. It's a 2 and a 40, and if you glue them together, the sentence falls to pieces. In Danish a number below a hundred is written as *one* word. So if there are spaces, they really are two numbers. That's what the rules say, and the machine follows the rules.

But a person who is *talking* doesn't put in spaces! They're put in by the speech recogniser, back in chapter 2. And if it puts them in where they shouldn't be, then you say *a timer for* tre og fyrre *minutes*, and get three.

So who's right?

I had to go back and write this under my own question:

> *That reading is correct too … flipping the setting would just move the bug.*

It isn't a mistake that can be corrected. **It's a sentence that means two things.** What you'd really want is for the machine to say: *it's probably 43, but it could be 3 and 40. What is the rest of the sentence about?* If it goes on with *minutes*, it's one. If it began with *between*, it's the other.

That's what you do. You've never noticed.

(The Norwegians don't have the problem, by the way. The old way of counting was always written with spaces there. And so *tre og førti* is 43, on the other side of the water, in a language where nearly every other word is the same.)

:::try
Take a number between 21 and 99 to [the sentence machine](https://emkay.ai/ovos-guide/sentences/machine.html), and say it in as many languages as you know. Then find somebody who speaks one you *don't* know, and get them to teach you 97.

If you know Danish or German: try it together, and apart.
:::

:::hood
This table wasn't typed in by hand. When the book is made, a small program asks the parser again, and writes down what it says. So if somebody finds a clever way out of *tre og fyrre*, the 3 will turn into a 43 all by itself, and this chapter will be a bit confusing. I look forward to it.
:::

## The riddle

*"How many eggs did you buy?"* *"A dozen."* 12.

*"How many times have I told you?"* *"A thousand."* 1000?

## Look it up

[Danish numbers](https://snl.no/danske_tall) ·
[When Norway voted](https://snl.no/den_nye_tellem%C3%A5ten) ·
[The question about *fire og tyve*](https://github.com/TigreGotico/numtag/issues/253) ·
[ovos-number-parser](https://github.com/OpenVoiceOS/ovos-number-parser) ·
[The sentence machine](https://emkay.ai/ovos-guide/sentences/machine.html)
