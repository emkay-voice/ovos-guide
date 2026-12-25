import random

from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    def initialize(self):
        self.tin = self.settings.get("tin", ["carrot cake", "chocolate cake", "apple pie"])

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        if self.tin:
            self.speak("There is " + " and ".join(self.tin) + ".")
        else:
            self.speak("The tin is empty.")

    @intent_handler("eat.intent")
    def handle_eat(self, message):
        if not self.tin:
            self.speak("There is nothing left to eat.")
            return
        cake = random.choice(self.tin)
        self.tin.remove(cake)
        self.settings["tin"] = list(self.tin)
        self.speak(f"You ate the {cake}.")

    @intent_handler("bake.intent")
    def handle_bake(self, message):
        cake = message.data["cake"]
        self.tin.append(cake)
        self.settings["tin"] = list(self.tin)
        self.speak(f"Now there is {cake} in the tin.")
