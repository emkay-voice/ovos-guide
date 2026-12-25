from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.tell_how_many("three")

    def tell_how_many(self, cakes):
        half = cakes / 2
        self.speak(f"Half of them is {half}.")
