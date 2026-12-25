from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    def initialize(self):
        self.cakes = 3

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.cakes = self.cakes - 1
        self.speak(f"Now there are {self.cakes}.")
