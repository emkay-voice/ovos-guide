# 11. Lamps from five shops

Take out the list from chapter 1. If your home's like most people's, there are at least three different letters on it.

There's a lamp from IKEA, two from Philips that you were given, and something behind a switch that an electrician put in. And there's an app for each of them. The lamps don't know that the others exist.

You don't want to say *"turn on the light in the kitchen with the IKEA app"*. You want to say *"turn on the light"*.

## One home

The house talks to each of them in its own language, and puts it all together into **one home**. Then it's forgotten who sold you what.

If IKEA calls a room *Kitchen*, and Philips calls it *Kitchen*, then it's the same kitchen. The house does that by itself.

![Two pictures. The tile Home: 15 things in 5 rooms, Calendar, Home Assistant, Home buttons, Intercom, On the network, Speakers, and the hubs. And Add a hub: Home Assistant, Homey Pro, Hubitat, IKEA DIRIGERA, LK IHC, openHAB, Philips Hue, Shelly and Zigbee2MQTT.](../images/home.png "full")

## Bring them in

Press **Home → Add a hub**, and take yours. There are two sorts:

| The easy ones | The ones that want to know something first |
|---|---|
| **IKEA DIRIGERA**, **Philips Hue**: press the button on the hub | **Homey Pro**: an address and a key |
| **Shelly**: they're found by themselves | **Hubitat**: a link from its *Maker API* |
| **openHAB**: it's found by itself, or with a key | **Zigbee2MQTT**: the address of your broker |
| | **LK IHC**: address, user and password |
| | **Home Assistant**: log in, and see the next chapter |

What you type in is kept locked up in the house, and isn't shown to you again.

:::warn Some of them are guesswork
openHAB and Zigbee2MQTT have been tried against the real thing. Homey, Hubitat and IHC have been written from what their makers say they do, and nobody with one has tried them yet. Have you got one? Then [we'd like to talk to you](https://github.com/orgs/emkay-voice/discussions/categories/smart-home).
:::

## Names you'd say out loud

Lamps come with silly names. *TRADFRI bulb 3* is a good name for a computer and an awful one for a mouth.

Go to **Home → Devices and rooms**, and go through the list once. Call things what *you* call them.

![The list of devices. Water sensor in the bathroom with its battery at 95 %. Bedside lamp in the bedroom, off, with a button to turn it on. Front door in the hallway.](../images/rooms.png)

Say them aloud while you do it. If two names sound alike, change one of them. *The ceiling lamp* can easily be in three rooms, because the house knows which room you're in.

## When the home speaks first

A home isn't just something you turn on. Things happen in it as well.

**Water and smoke are always said**, on every Emkay in the house. You can't turn that off by accident. Everything else, like a door that opens or a button that's pressed, is silent until you ask for it. A home that comments on everything you do is unbearable.

:::warn It isn't an alarm
It's nice that the house says it when the washing machine leaks. But it's a computer in a cupboard with a plug and a network. **It never replaces a real smoke alarm** on the ceiling, with a battery in it.
:::

## What isn't there

There are no locks. No garage doors, and no burglar alarms. If you've got a clever lock on your front door, the house pretends not to notice.

It isn't something we've forgotten. A voice can come from a television, from the street, or from a child who's good at imitating you. A lamp that's turned on by mistake is funny. A door that is, isn't.

:::try
Give a lamp a name that only your family understands. *The ugly one. Auntie's lamp.* Then ask a guest to turn it on.
:::

## Look it up

[The home, in the manual](https://emkay.ai/manual/10-the-home.html) ·
[All the brands](https://emkay.ai/manual/10-the-home.html#the-brands) ·
[A demo home to play with](https://github.com/emkay-voice/ovos-home-plugin-demo)
