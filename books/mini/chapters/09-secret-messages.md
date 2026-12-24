# 9. Secret messages

There's something I haven't told you.

All the time, while you've been talking to Emkay, there have been messages flying around inside it. Hundreds of them. The ears send them. The skills send them. So does the voice. And in this chapter you're going to read them. And then you're going to
**fake** some.

## The bus

Imagine a class where nobody is allowed to talk to anybody. They can only write notes, and read them out loud to the *whole* room.

*"To everybody: somebody asked what the time is."*

Most of them don't care, and carry on with what they're doing. But one of them knows what the time is, so she writes: *"To everybody: it's ten past four."* And the one who sits by the loudspeaker thinks *ah, that's for me*, and says it out loud.

That's how Emkay works on the inside. The place where all the notes are read out is called the **bus**.

:::word message
A note on the bus. It has a **name**, so everybody can see what it is about, and some **data**, which is what's written in it. The name of the note that makes Emkay talk is `ovos.utterance.speak`. (An *utterance* is just a fancy word for something somebody says.)
:::

## Send a fake one

Open the terminal from the last chapter. Turn up the sound. Then write this, all on one line:

```
bus emit ovos.utterance.speak '{"utterance": "There is a spider on your head"}'
```

Emkay says it! And there isn't any skill behind it. *You* wrote the note. The voice just read it out, because it has no idea who sent it. It doesn't even wonder.

Look closely at the last part. Inside the curly brackets, there's a name, a colon, and what goes with it. Every `"` and every bracket has to be there. If it doesn't work, it's nearly always a missing `"`. (It is for grown-ups, too.)

Can you do this one?

```
bus emit ovos.face.expression '{"name": "wink", "seconds": 5}'
```

![The terminal says it has sent the message, and Emkay beside it winks](../images/t_wink_all.png "full")

:::try
Try other faces: `laughing`, `skeptical`, `proud`, `evil`. Then make a grown-up sit down in front of Emkay, go behind them, and type.
:::

## Listen in

You can read other people's notes, too. Write this, and then say something to Emkay:

```
bus watch
```

Every line is a note somebody sent. When you've seen enough, hold down **Ctrl** and press **C**. That means *stop* in every terminal in the world.

## The secret agent

Time for something with a password. Write:

```
sh ~/scripts/agent.sh
```

There is an agent in your Emkay now. Ask it: *are you a spy*. It says: *"Secret agent? Me? No no no."* Of course it does.

But it's listening for a note called `agent.knock`. So knock:

```
bus emit agent.knock
```

**"I am just a normal computer. Go away."**

Hmm. Perhaps you need a password?

```
bus emit agent.knock '{"password": "please"}'
```

Not that one either. You could go on guessing all night. *Or* you could do what a real agent does, and look for it. You know a command that finds a word in all the files in a folder.

:::mission What is the password?
The agent lives in the folder `~/agent`. Find the password, and knock with it. It's about biscuits again.

(Stuck? The word you're looking for could be `PASSWORD`. And the tool is from the attic.)
:::

## What did we just learn?

You just broke into something. It was easy, because the password was lying there, in the code, where everybody could read it. Real programs have been broken into in exactly that way. The people who made them thought *nobody will ever look in there*.

Somebody always looks in there.

And there was no lock on the bus. Anybody who can get to it can send a note and pretend to be anyone. So Emkay keeps its bus *inside*, where only you can get to it. In your Emkay, that is this web page.

:::warn
Finding holes in *your own* things is a great hobby, and some people do it for a living. Finding holes in *other people's* things, when they haven't said you may, is against the law. It is just like trying all the front doors in your street to see if one of them is open. Even if you don't take anything.
:::

:::hood
Why notes to everybody? Why don't the ears just call the skill?

Because then the ears would have to *know* the skill. And if somebody made a new one tomorrow, the ears would have to be told. With the bus, nobody has to know anybody. You can take the voice out and put in another one, and nobody else will notice. You
can add an agent, and nobody finds out.

In the drawer **When …** in Blocks, there's a block called *When the message comes on the bus*. So your own skills can listen for secret notes too.
:::

:::mission
- ⭐ **Easy:** Make Emkay say something, and make a face at the same time, with two notes in a row. Which one has to come first?
- ⭐⭐ **Harder:** Write a little play in a file called `play.sh`, with `bus emit` lines and `sleep 3` between them. Run it with `sh play.sh`.
- ⭐⭐⭐ **Boss level:** Change the agent's password. Open its code with `nano ~/agent/ovos_skill_agent/__init__.py`, change one word, save it, and wake up the agent again with `emkay skills load ~/agent`. Now try the old password.
:::

## What you can do now

- say what the bus is, and why it's there
- send a message, with data in it
- listen in
- explain to a grown-up why a password mustn't be in the code

If you did the boss level, then something happened that you may not have noticed. You changed some **Python**. In the next chapter, you'll do it on purpose.
