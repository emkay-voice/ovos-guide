# 12. Two heads under one roof

Perhaps you've had a **Home Assistant** for years. It knows every lamp, the washing machine, the car and when the bins are emptied. Do you have to choose now?

No. They're good at different things.

| | Home Assistant | Emkay Home |
|---|---|---|
| Looks after | everything you can measure and turn on | the conversation |
| Best at | *when this happens, do that*, graphs, a thousand gadgets | talking, telling, teaching, playing, finding the right room |
| You use it by | building it as you like it | asking |

Emkay Home isn't trying to be a new Home Assistant. It's got no dashboards and no history. So let each of them do what it's good at.

## Four ways of being friends

People get lost here, because there isn't *one* connection. There are four, and they go in different directions. You can use one or all of them.

**1. Emkay may use Home Assistant's lamps.** Under **Home → Add a hub → Home Assistant** you log in on Home Assistant's own page. Then its things are in the home, together with the ones from IKEA. The house sees exactly what you've chosen to show to voice assistants over there, and nothing else.

**2. Emkay may pass on what it doesn't know.** If you say something that only Home Assistant understands, like *"start the robot in the hall"*, the house can hand it over to Home Assistant's own assistant.

**3. Home Assistant can see your Emkays.** With the [OpenVoiceOS integration](https://github.com/emkay-voice/ha-ovos-integration), each Emkay becomes a device over there. So an automation can turn off the listening in the bedroom at night, or turn the volume down when the baby's asleep.

**4. Emkay can be the one who answers over there.** In Home Assistant you can choose who's behind the Assist button. Choose your house, and the button on your phone gets jokes, timers and stories too.

If you're in doubt, take number 1, and stop there until you miss something.

:::hood And if the box is Home Assistant's?
A Mark II can also be a loudspeaker for *Home Assistant*, without any Emkay Home at all. That's a fifth way, and it's in [the book about the Mark II](https://emkay.ai/ovos-guide/mark2/06-with-home-assistant.html).
:::

## The same lamp twice

If your IKEA lamps are in Home Assistant *and* in the house, the house has them twice. Then it doesn't know which one you mean, and begins to ask.

So choose **one way in for each lamp**. If Home Assistant's got them already and it works, leave them there. Only give the house what Home Assistant hasn't got.

:::break It says it doesn't know a lamp I can see in Home Assistant
Then Home Assistant hasn't been allowed to tell anybody about it. In Home Assistant, go to **Settings → Voice assistants → Expose**, and choose it. It's a good list to go through anyway. Not everything needs to be reachable by voice.
:::

:::try
Take an automation you already have. Is there a sentence that ought to start it? *"We're going out."* *"The film's starting."*

Make a scene of it in Home Assistant. The house sees the scene, and then you can say it.
:::

## Look it up

[Home Assistant, in the manual](https://emkay.ai/manual/10-the-home.html#home-assistant) ·
[The integration](https://github.com/emkay-voice/ha-ovos-integration) ·
[Home Assistant](https://www.home-assistant.io)
