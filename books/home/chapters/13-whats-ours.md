# 13. What's ours

A home isn't only lamps. There's a list on the fridge, a calendar with things crossed out, and somebody who shouts that dinner's ready.

## The list on the fridge

> **You:** Create a list called shopping.  
> **Emkay:** I've made the list Shopping in the house.
>
> **You:** Put milk on the shopping list.  
> **Emkay:** I've put milk on the list Shopping.

Do you hear those three words in the first answer? ***In the house.*** The list isn't on the tablet in the kitchen. It's with the house, so everybody's writing on the same one.

> **Somebody else:** What's on the shopping list?  
> **Emkay:** On the list Shopping: milk.

If you've also got lists in Home Assistant, it can use those too. It only asks which one you mean when there's more than one right answer.

:::break "Shopping list is unknown to me"
When we tried it, *"**add** milk to the shopping list"* got a strange answer, and *"**put** milk on the shopping list"* worked. It's a mistake in the house and not in you. Until it's been put right, *put* things on it.
:::

## The calendar

Under **Home → Calendar** you can make a calendar for the house, and you can give it the addresses of calendars you've already got: the school's, the one for the bins, the football club's. If you've got calendars in Home Assistant, they come along by themselves.

> **You:** Put dentist in the calendar on Monday at 3 pm.  
> **Emkay:** I've put Dentist in the calendar Monday at three o'clock.
>
> **Somebody else:** When is the dentist?  
> **Emkay:** Dentist: Monday at three o'clock.

You can ask about a whole day too: *"What are we doing today?"*

Then there's the difference that we've met before. The family's calendar is **ours**, and it's in the house. Your own is **yours**, and it goes with you through My Emkay. If you ask your own phone, you get one answer made out of both.

## What comes round again

Some things aren't appointments. They're just how the week looks. Maths on Monday, the early shift, handball on Thursday. Nobody wants to type *that* into a calendar forty times.

That's what a **schedule** is for. You fill in *one* week, and it goes round and round.

![Two pictures of the page Calendar. One calendar and three schedules, among them School week, which is Emil's, and Sofie's shifts. And the entries: Swimming on Monday from 9 to 10:30 for Class 3B, and Maths, English and PE on Monday in the school week.](../images/calendar.png "full")

On the same page, make a new one, and choose **Schedule**. Then write **whose** it is. That's the important bit, because it's the name you'll be asking for:

> **You:** What does Emil have on Monday?  
> **Emkay:** Emil Monday: Maths at eight o'clock, English at nine fifty and PE at noon.

*PE.* So that's where the gym clothes should have been.

It can also be a week that isn't the same every time. Sofie works early one week and late the next. So hers has got **two** weeks, and the house keeps count of which one it is:

> **You:** What does Sofie have on Monday?  
> **Emkay:** Sofie Monday: Late shift at three o'clock.

There can be up to four weeks before it begins again. And *whose* doesn't have to be a person:

> **You:** What does class 3B have on Monday?  
> **Emkay:** Class 3B Monday: Reading at eight o'clock and Swimming at nine o'clock.

A classroom, a meeting room, a van, or whose turn it is to cook. If it goes round, it's a schedule.

:::break It doesn't understand every way of asking
*"What does Emil have on Monday?"* worked. When we asked the same thing about Tuesday, the house didn't understand. *Today* and *tomorrow* did better than the names of the days. It needs more practice, so if one way doesn't work, try another.

And for now you only get the answer *said*. Seeing the day or the week on the screen is [on the wish list](https://github.com/emkay-voice/ovos-skill-calendar/issues/8).
:::

## The music

> *"Play some music in the living room."*

There are two sorts of music in a house. There's what you've **got**: a folder with files, the radio, and so on. And there's what it can **come out of**: the Emkay itself, or the loudspeakers in the house, like a Chromecast, a DLNA speaker or a player in Home Assistant.

Under **Home → Speakers** you put the loudspeakers in rooms, exactly as you did with the lamps. Then *in the living room* works for music too.

## Dinner's ready!

The house can also carry a message:

> *"Send a message to the bedroom saying dinner is ready."*

It's said aloud up there, and somebody can answer.

A message is a strange thing for a house. It isn't lent to anybody, it's *sent*. And there's a little rule that's more important than it looks: **a message can never be an order**. If you send *"turn off the light"* to the bedroom, the bedroom says *"turn off the light"*, out loud, and does nothing. Otherwise anybody with an Emkay could do anything at all in somebody else's room.

:::warn Not everywhere yet
Messages work between Emkays that **think for themselves** and share with the house. When we tried with two that thought *in* the house, it answered *"I can't find a device called the bedroom"*. They can't be found by their names yet. It'll come.
:::

:::try
Make a schedule for whose turn it is: to cook, to walk the dog, to empty the dishwasher. Give it as many weeks as it takes to be fair.

Then, when the discussion begins, you don't have to say anything. Ask the house.
:::

## Look it up

[What the house lends](https://emkay.ai/manual/09-sharing-and-lending.html#what-the-house-lends) ·
[Sent, not lent](https://emkay.ai/manual/09-sharing-and-lending.html#sent-not-lent-messages-between-the-devices) ·
[Intercom](https://github.com/emkay-voice/ovos-skill-intercom) ·
[Calendar, lists and schedules](https://emkay.ai/manual/13-skills.html#how-the-calendar-skills-fit-together)
