from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        kind = "carrot"
        if kind == "chocolate" or "vanilla":
            self.speak("My favourite.")
        else:
            self.speak("No thank you.")
