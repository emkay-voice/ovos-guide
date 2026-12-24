# 11. Is it clever, or is it guessing?

Finish this sentence, quickly:

> The cat sat on the …

You thought *mat*, didn't you? You didn't see a cat. You didn't see a mat. You have just heard that sentence so many times that the word came all by itself.

Congratulations. You have just worked like a **language model**.

## A machine that guesses the next word

The answer machines that everybody is talking about, the ones that write essays and poems and know everything, are built around one very simple trick. They look at some words, and guess **which one comes next**. Then they
add it, look again, and guess once more. And again. And again.

That's all? Yes. And no. They've read so much, and they are so good at guessing, that it often comes out very clever. But it's still guessing.

You can see it with your own eyes. There's a small language model that can live in *your browser*, just like Emkay.

:::warn
It isn't *that* small. It's a bit more than **1 gigabyte**, about as much as an hour or two of film, and it's fetched the first time. So use Wi-Fi, not a phone's mobile data, and ask the grown-up who pays. On an old computer it may be slow, or not work at all. If so, just read on. I've written down what happened when I did it.
:::

1. Go to **[Blocks](https://blocks.emkay.ai)**, and press **🎙️ Make it by talking**. (Save your blocks first! It clears the table.)
2. When Emkay is awake, or when you've pressed *Begin without sound*, find *✨ Free description* on the card, and choose **a small language model in this browser**.
3. Press **🔮 What would the model write next?**

Write the beginning of a sentence. You get the five it finds most likely, and **how sure it is**:

![Once upon a time there was a: young 6.4 percent, king 4.9, little 4.6, boy 3.3, beautiful 2.9](../images/l_once.png "full")

(The little `␣` is a space.) It isn't just one word. It's a whole list, and there's never a word that is 100 % right. Click one of them, and it's added to your sentence. Then the machine guesses again.

I wrote *The old wizard opened the*, and took the top one every time:

> The old wizard opened the chest and took out a golden apple.

That's quite good! And nobody thought of it. There wasn't any wizard, and there wasn't any plan. When it wrote *golden*, it didn't know yet that there would be an apple.

:::try
Write a fairy tale. Always choose the one at the **top**. What sort of story is it? Now do it again, but always choose the **bottom** one.

That's a real thing, by the way. The people who build answer machines decide how often they may choose something from further down the list. Too little, and they're boring. Too much, and they talk nonsense.
:::

## It doesn't know when it doesn't know

Here comes the important bit. Write this:

> The capital of Emkayland is

There isn't any Emkayland. I made it up just now. A person would say *"there's no such place"*. But this is what I got:

![The capital of Emkayland is: planning 26.5 percent, located 13.2, a space 11.5, moving 4.2, Em 4.0](../images/l_land.png "full")

It didn't stop. It didn't wonder. It just wrote what usually comes after words like that. It's the only thing it can do.

And try this one, which *does* have an answer:

> The capital of Denmark is

I got *a* at the top, with 10 %, and *Copenhagen* just after it, with 9 %. That doesn't mean it didn't know. It means that many different sentences can begin like that. *The capital of Denmark is **a** beautiful city …* It isn't looking the answer up. It's looking for words
that fit.

:::word hallucination
When a language model says something that isn't true, and sounds completely sure about it. It isn't *lying*. When you lie, you know what's true. (The skill in chapter 3 lied. It had it in a box!) The model has no box with *true* in it. It just has words that fit well together.
:::

## Two kinds of clever

So now you know two kinds of machines.

| | Your skills | A language model |
|---|---|---|
| It works by | following orders | guessing the next word |
| Ask it twice | you know what you'll get | you might get something else |
| Something it hasn't seen before | *I'm not sure I understood you* | an answer, always |
| When it's wrong | you can find out why | nobody can say exactly why |
| Good for | *turn off the light* | *write a poem about the light* |

Neither of them is the *best*. But would you let the one on the right look after the front door? And would you ask the one on the left for a poem?

Emkay is made of the kind on the left. That's why it sometimes says that it doesn't understand you. It's a bit annoying. But it is *honest*.

:::break
Try to trick the model into saying something wrong, and very sure of itself. Things that work well:

- somebody who doesn't exist: *The famous explorer Bertha Pudding was the first to*
- a sum: *17 times 23 is*
- something you know everything about, and nobody else does: your own street, your own football team

Then ask Emkay *what is seventeen times twenty three*. It has a calculator. It doesn't need to guess.
:::

## So when can I trust it?

Think of a friend who has read a million books, never says *I don't know*, and sometimes makes things up without noticing. He'd be a great friend! You could ask him for ideas, for a rhyme, or to explain something in another way. But you'd never let him do your
homework without checking it. And you'd never ask him which mushrooms are safe to eat.

Three good rules:

1. **Can I check it?** Then ask away, and check it.
2. **Does it matter if it's wrong?** If somebody could get hurt, or it's about your body, ask a real person.
3. **What am I telling it?** Most of the big answer machines *are* in a data centre. Whatever you write is sent there. So no names, no secrets, and nothing about others that they wouldn't like. (The small one in your browser doesn't send anything. That's the point of it.)

:::teacher
There is a teacher for this too, the **AI Teacher**, and it uses *itself* as the example. Find it in the [Emkay Store](https://store.emkay.ai). You can ask it *how do you work*, *are you listening to me* or *is everything online true*.
:::

:::hood
How did it learn to guess? Somebody showed it an enormous amount of text, with the next word hidden. It guessed. When it was wrong, a lot of little numbers inside it were turned a tiny bit, so it would guess better next time. Then the next word. Billions of times.

In the end, there are over a thousand million of these little numbers in the *small* one you've just tried. No human being has decided what each one means. That's the reason why nobody can tell you exactly why it said what it said.
:::

:::mission
- ⭐ **Easy:** Play language model with somebody. You each say one word at a time, and together you make a story. No thinking ahead! Who was in charge of it?
- ⭐⭐ **Harder:** Make a test of five questions you know the answers to. Try them on an answer machine, together with a grown-up. How many were right? And how many of the *wrong* ones sounded just as sure?
- ⭐⭐⭐ **Boss level:** Make a tiny language model yourself, out of blocks. Use **say one of** three times in a row: one for who, one for what they did, and one for where. *The dog / ate / in the bathtub.* Why does it nearly always sound like a sentence? And why is it nearly always nonsense?
:::

## What you can do now

- explain what a language model does, in one sentence
- say why it makes things up, and why that isn't lying
- decide when to use one, and when not to
- choose between a machine that follows orders and one that guesses

Knowing the difference is worth more than any skill in this book. And now it's time to show somebody what you've made.
