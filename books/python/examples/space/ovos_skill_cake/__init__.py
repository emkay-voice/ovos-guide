from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        cakes = 3
        if cakes == 0:
            self.speak("There is no cake.")
            self.speak("I am sorry.")
