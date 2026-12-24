# 8. White text on black

You've seen it in films. A dark room. A black screen with white letters on it. Somebody types very fast, and says *"I'm in."*

It's called a **terminal**. It looks difficult, and that's because it doesn't have any buttons. But do you know what? You already know how to use one. You write something to Emkay, and it answers. A terminal is just the same. It's
a chat with a computer that is a bit short with you.

## Open it

This book has its own Emkay, with a terminal beside it. **[Open it here](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-guide/main/books/mini/profile/mini-nerds.json)**, on a computer with a keyboard.

![Emkay on one side, and a black terminal on the other](../images/profile.png "full")

At the bottom, it says something like this:

```
emkay@app:~$
```

It's called a **prompt**. It means *I'm listening. What do you want?* You write something, and press **Enter**. Nothing happens until you press Enter, so take all the time you need.

:::warn
You can't break anything here. The whole computer you are typing to is inside this one web page. Close the page, and it's gone. Open it again, and it's as good as new.

A terminal on a *real* computer is another matter. In there, a command can delete your mum's holiday pictures without asking first. So use this one, and never copy a command from the internet into a real terminal if you don't know what it does.
:::

## Say something

Try these, one at a time:

```
date
whoami
cowsay "I am in a terminal"
```

![Emkay in letters, with a speech bubble: I am in a terminal](../images/t_cowsay.png "full")

The first word is a **command**. That's the thing you want done. What comes after it is what you want it done *to*. `cowsay` is the command. The rest is what it should say. (It used to be a cow. Programmers have been
making that cow say silly things for more than twenty-five years.)

Now turn up the sound:

```
ovos-speak "I am the computer"
```

You just made a computer talk by typing. *I'm in.*

:::try
What if you write something wrong? Write `cowsya hello`. The terminal says it doesn't know that one. It isn't angry. Press the **arrow up** on your keyboard, and your last line comes back, so you can fix it.

Arrow up is the best key there is. The next best is **Tab**. Write `cow` and press it.
:::

## The last biscuit

Somebody has hidden the last biscuit, and you're going to find it. First, you need a house to look in:

```
sh ~/scripts/treasure.sh
```

This is the house:

![The house as a tree: an attic with twelve boxes, a garden with a dog and a shed, and a kitchen](../images/t_tree.png "full")

All the rooms are **folders**, and in the rooms there are **files**. You know folders already, from every computer you've used. In there you click on them. In here, you *walk*.

You only need three words:

| Write | It means |
|---|---|
| `ls` | **list**: what's in this room? |
| `cd kitchen` | **change directory**: go into the kitchen |
| `cat note.txt` | read what is on the note (it has nothing to do with cats) |

And one more, that is easy to forget: `cd ..` with two dots. It means *back out again*.

Go inside, look around, and read the first note:

```
cd ~/house
ls
cat start.txt
```

Now you're on your own. Follow the clues! If you get lost, `pwd` tells you where you are, and `cd ~/house` takes you back to the front door.

(Go on. I'll wait here.)

…

Did you find the attic? With all the boxes? You could read them one by one. There are twelve, it's boring, and your fingers get tired. *This* is where a terminal beats a mouse. Go back to the front door, and write:

```
grep -r biscuit attic
```

`grep` looks for a word, in every file, in the whole attic, before you can blink. It would have taken just as long if there had been a thousand boxes.

:::word command
One word that makes the computer do something. The names are so short because they were made around 1970, when you wrote to a computer on something like a typewriter, slowly and with a lot of noise. If you had to hammer *list* fifty times a day, you'd call it `ls` too.

They haven't changed since. If you learn `ls` today, it will most likely still work when you're a grandparent.
:::

:::break
Try to read something that isn't there:

```
cat fridge.txt
```

`cat: fridge.txt: no such file or folder`

Read it slowly. It tells you **who** is complaining (cat), **what** about (fridge.txt), and **why** (there isn't one). Error messages look scary, but nearly all of them are built like that. Most people see red letters and stop reading. You
don't. That makes you better than most people.
:::

## X-ray, without the clicking

Do you remember the detective work in chapter 7? There's a command for that:

```
xray "tell me a joke"
```

![The X-ray in the terminal: who took the sentence, what was said, and when](../images/t_joke.png "full")

There it is, all of it. Who took it, what they said, and how many seconds it took. Try it with your own questions, and with complete nonsense: `xray "blorp the zonk"`.

:::hood
Why do people still use this, when we have mice, and touch screens, and Emkay?

Because a line of text can be **saved**. `treasure.sh` is just a file with commands in it, one on each line, and the computer reads them from the top. Look for yourself: `cat ~/scripts/treasure.sh`. You can't put a hundred mouse clicks in an e-mail and send them to
a friend. But you can send them a hundred lines.
:::

:::mission
- ⭐ **Easy:** Make a room of your own. `mkdir bathroom` builds it, and `echo "It is wet in here" > bathroom/note.txt` puts a note in it. Read it with `cat`.
- ⭐⭐ **Harder:** Make a treasure hunt for somebody else. At least four rooms, a clue in each, and one box with something nice in it.
- ⭐⭐⭐ **Boss level:** Write your hunt as a script. `nano hunt.sh` opens a place to write. Put your commands in it, save, and run it with `sh hunt.sh`. Now you can build the house again and again. (And yes, that *is* programming.)
:::

## What you can do now

- write a command, and fix it when it's wrong
- walk around in folders, and read files
- find one word in a thousand files
- read an error message without being scared of it

Keep the terminal open. We need it for something secret.
