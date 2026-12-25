# 10. A link that builds an Emkay

Say you've got an Emkay that you're pleased with. It speaks Danish, it knows Ludo, and it doesn't sing. You'd like a friend to have one just like it.

You could write a list. *First you press here, then you choose this, then you scroll down until …* Nobody's ever followed a list like that right to the end.

Or you could send them a link.

## What's in a link?

An ordinary one is an address, and that's that. But you're allowed to write something after it:

```
https://app.emkay.ai/?setup=demo-family
```

Everything after the question mark is a little note that you pass on at the door. *I'd like the one for families, please.* Emkay reads the note before it starts, and starts as something else.

The note can name one of the setups that we've made. Or it can be the address of one that **you** have made. It's called a **profile**, and it looks like this:

```json
{
  "id": "the-lid",
  "name": "The one from the book",
  "lang": "en-US",
  "terminal": true,
  "skills": {
    "remove": ["ovos-skill-karaoke"],
    "add": ["ovos-skill-kalaha"]
  },
  "scripts": {
    "hello.sh": "ovos-speak \"Hello from inside\"\n"
  }
}
```

You can nearly read it aloud. *It's called that, it speaks English, there's a terminal. No karaoke, but Kalaha. And there's a script in it.*

## All of it in the link

But then the file would have to be somewhere on the internet. That's a nuisance, if it's only for one person.

So there's a trick. You can crumple up the whole file and put it **in the link itself**:

```
https://app.emkay.ai/#setup=eyJpZCI6InRoZS1saWQiLCJuYW1lIjo…
```

It looks like somebody fell asleep on the keyboard. But it's the text from up there, only written with other letters. Mine came to 467 characters. It's **a whole Emkay in half a page of letters**. You could put it in a text message. You could make a QR code of it, and hang it on a wall.

Did you spot the difference? There's a `#` instead of a `?`. It looks like nothing, and it means a lot. Browsers have a rule: what's after a `?` is sent along to the server. What's after a `#`, **the browser keeps to itself**. So we have no idea what you've put in yours. It never comes past us.

You don't need to do it by hand. ⚙ → **Backup & share** → *Share my setup* gives you a link to the one you have right now. There's never a password in it, or anything you've said.

## The card at the door

Now stop for a moment. What have we just made?

A link that can change what an assistant does. An assistant with a *microphone*.

If you were nasty, you could make one that sent everything that was said somewhere else. And then you'd write: *look, a funny one with cats!*

That's why there's a card first, whenever a link comes from anywhere other than us:

![A card before Emkay starts: This setup comes from link. It will speak American English, get kalaha from the store, leave out karaoke, and open the terminal with 1 scripts that only run when you start them. Two buttons: Start it, and No, start my own Emkay.](../images/card.png)

It says what's about to happen, in plain words. If it's something that sends your voice out of the house, it's in red. And notice that one of the answers is **No**, and that it's just as easy to press.

The one it starts has a storage of its own as well, a cupboard beside yours. You can try it and throw it out, and your own Emkay will never know.

And scripts **never** start by themselves. They're put on the table. You're the one who has to pick them up.

:::warn Read the card
It's a good card, but it only helps if somebody reads it. If there's something on it that you don't understand, then press *No*. You haven't lost anything. You can always ask the one who sent you the link.
:::

## What they're used for

- **These books.** There are links in several of them that open an Emkay where everything's ready. This is how.
- **Those who are testing something.** *"Here's an Emkay in German, with the new skill, and the three sentences that go wrong."* One link.
- **A tablet at the library.** There's a kind that forgets everything between one person and the next. That kind can only come from us. A stranger's link can't lock your Emkay.

:::break Make one
Copy the profile above, and change it into an Emkay for somebody you know. What should it be called? What should be taken out? What should it say in the script?

The easy way is to set up your own just as you'd like it, and then press *Share my setup*.

Send it to them. And ask them to **read the card aloud** before they press.
:::

## Look it up

[Profiles, in the manual](https://emkay.ai/manual/17-profiles.html) ·
[Our own profiles](https://github.com/emkay-voice/emkay/tree/main/web/setups) ·
[Who else has a key?, in the house book](https://emkay.ai/ovos-guide/house/)
