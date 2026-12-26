# 6. With Home Assistant

This chapter's for you if you've got a Home Assistant. If you haven't, go on to chapter 7.

We take it in four steps. The third is the one that everybody forgets.

## Step 1. Say who thinks

Touch **With Home Assistant** on the screen. Or do it on the page: **Where Emkay thinks**, choose it, and press **Change**.

If you want a *display* instead of a *speaker*, change it in the box underneath, **What the device is**.

## Step 2. Let Home Assistant find it

Open Home Assistant, and go to **Settings → Devices & services**. After a little while there's something new under *Discovered*. Press **Add**.

You don't have to install anything. No add-on, no integration from somewhere else, no long key to copy. Home Assistant already knows how to talk to small devices, in a language called **ESPHome**, and Emkay speaks it.

As a speaker, there are **two** of them:

| It's called | What is it? |
|---|---|
| **Emkay emkay-1234** | the box itself: its update, its face, its screen, restart |
| **Emkay Assist emkay-1234** | the voice: the wake word, and which assistant answers |

Add both. As a display, there's only the first one, and the voice is in there too.

## Step 3. Let it ask for things

Now it's there. You talk to it, and nothing happens. **This is where people give up.**

Home Assistant is careful. A new device isn't allowed to ask it to do things until you've said yes. So find it under **ESPHome** in *Devices & services*, open its options, and tick:

> **Allow the device to perform Home Assistant actions**

- As a **speaker**, it's *Emkay Assist emkay-1234* that needs it.
- As a **display**, it's *Emkay emkay-1234*.

Until you do that, Home Assistant never sends the voice part to it. It isn't broken. It's waiting for permission.

## Step 4. Try it

> **You:** Hey Emkay. Turn on the light in the kitchen.

You should see the face listen, and then hear an answer. What you said and what it answered are on the screen as well.

![Emkay's face on the screen, with a speech bubble: It's half past seven. At the top left you can see what it heard: what time is it.](../images/talk.png)

If the light doesn't come on but it *answers*, then the box has done its part. It's Home Assistant that doesn't know which lamp you mean. Ask the same thing by typing it to Assist in Home Assistant. If it doesn't work there either, that's where you need to look.

## The screen has to log in too

If you'd like to see your dashboard from Home Assistant on the screen, or the house's buttons, then the *screen* has to be allowed in. That's something else than step 3. The voice and the screen each have their own door.

On the page, under **Where Emkay thinks**, or **Emkay Assist** if it's a speaker, there's a button to log in. It opens *Home Assistant's own* login page on your phone. You type your password there and not to Emkay, and you only do it once.

![The page Emkay Assist: it is connected to Home Assistant, the screen is logged in, and when nobody talks it shows Emkay's face. Under it there are buttons to start again, to log in, to log out and to turn on SSH.](../images/assist.png)

As a **speaker**, you can then choose what you want to look at when nobody's talking:

- **Emkay's face.** The small house in the corner shows your dashboard.
- **Your dashboard.** Then the face comes when you talk to it, and goes away again.

As a **display**, the small house gives you the buttons from chapter 5, with your own rooms.

## What else you've got in Home Assistant now

Whatever you've chosen, the box is a device over there. You can change its face, turn its screen down, start it again and update it, all from where you do everything else. So you can also do things like this:

:::try
Make an automation in Home Assistant: *when the last one goes to bed, turn off the light in Emkay's screen.* And another one that turns it on in the morning.

It's called **Screen**, and it behaves like any other lamp.
:::

:::break It wakes up when nobody called?
*Hey Emkay* is a young wake word, and as a speaker with Home Assistant it's sometimes too eager. In Home Assistant, on **Emkay Assist**, you can choose **Okay Nabu** instead. It's had many more voices to practise on.
:::

## Look it up

[In Home Assistant, in the manual](https://emkay.ai/manual/18-on-a-device.html#in-home-assistant) ·
[ESPHome, at Home Assistant](https://www.home-assistant.io/integrations/esphome/) ·
[The plugin that makes it a device](https://github.com/emkay-voice/ovos-PHAL-plugin-esphome) ·
[Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant)
