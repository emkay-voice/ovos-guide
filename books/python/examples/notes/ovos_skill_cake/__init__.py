from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        self.speak("There is cake.")

    @intent_handler("eat.intent")
    def handle_eat(self, message):
        self.speak("Yum.")
