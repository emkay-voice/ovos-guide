# 4. Emkay asks you

So far, you have asked and Emkay has answered. Let's turn it around.

In this chapter, *you* have to know the answer. Emkay keeps the score, and it doesn't care how nicely you smile.

## What's your name?

Take a **When someone says**, and write *quiz time* in it. Then open **Speak**, and find the block called **ask**.

It has two holes in it. In the first one, you write the question. In the second, you choose a **variable**. That's a box with a name on it, as in the last chapter. This time, it isn't you who puts something
in the box. It's the person who answers.

Click the little arrow, choose **Rename variable**, and call the box *name*. Then put a **say** under it:

![When someone says quiz time: ask What is your name, and put the answer in name. Say Hello {name}. Nice hat.](../images/c_q0.png)

See the curly brackets? `{name}` means *look in the box called name, and say what is in there*. If you forget them, Emkay just says the word "name". (Try it!)

:::try
Say *quiz time*. Wait until Emkay has asked. Then answer *Bob*.

**"Hello Bob. Nice hat."**

Now run it again, and answer *a wet sock*.
:::

Did you notice something? *Bob* isn't something Emkay understands. If you just say *Bob* to it, out of the blue, you get *I'm not sure I understood you*. But right after a question,
Emkay knows that the next thing it hears is the **answer**. It works like that with people, too. If somebody walks up to you and says "seven", you think they are strange. Unless you have just asked them what time dinner is.

## Is it right?

Now for a real question. You need three new things:

- **… is right if it is …**, from **Speak**. It compares an answer with the right one.
- **if / else**, from the last chapter.
- a box called *points*, with a **change points by 1** from **Variables**.

![Set points to 0. Ask for the biggest animal in the world. If the answer is right: say Right, and change points by 1. Else: say No, it is the blue whale. At last: say You got points points.](../images/c_q1.png "full")

Read it from the top, out loud, before you try it. That's what the professionals do. (Some of them do it to a rubber duck. Really. Look up *rubber duck debugging*.)

:::try
Answer *is it a blue whale*. That isn't the same as *blue whale*, but you still get your point. The block looks for the right answer **inside** what you said.

It can count as well. If the right answer is *8*, you may say *eight*.
:::

## Another question

You want more than one question, of course. Right-click on the **ask** block, and choose **Duplicate**. Do the same with the **if**. Snap the copies in, just before the last **say**, and change
the words.

Two questions are fine. Ten questions make a very long pile. That's all right! It's how everybody starts.

:::break
Move **set points to 0** down, so it comes just before the last **say**. Now play, and answer everything right. How many points do you get?

None! Emkay counted them all, and then it emptied the box, one moment before it looked in it.

*Where* a block is matters just as much as *what* it is. A program is a recipe. You can't put the cake in the oven before you've made it.
:::

:::word bug
A mistake in a program is called a **bug**. In 1947, some engineers in America had a huge computer that didn't work, and when they opened it, there was a moth inside. They taped it into their notebook. The
word is older than that, but it's still the best bug anybody has ever found.
:::

:::hood
A piece of it, tidied up a little:

```python
self.answer = self.get_response("ask_1") or ""
if _answer_is(self, self.answer, "blue whale"):
    self.speak_dialog("say_1")
    self.points = self.points + 1
```

Look at the last line. In maths class, *points = points + 1* would be nonsense. Nothing is one bigger than itself! But here, `=` doesn't mean *is the same as*. It means **put this in the box**. Take what's in
the box, add one, and put it back.
:::

:::mission
- ⭐ **Easy:** Make a quiz about yourself. How well does your family know you?
- ⭐⭐ **Harder:** Give the player a different ending. If they have all the points, Emkay cheers and looks *proud*. Else, it is very polite about it.
- ⭐⭐⭐ **Boss level:** Make a quiz where the wrong answer costs a point. What happens if you get below zero? What does Emkay say then?
:::

## What you can do now

- **ask** a question, and keep the answer
- put what's in a box into a sentence, with `{ }`
- check if an answer is right, and count points

Next: a bit of luck. And eggs.
