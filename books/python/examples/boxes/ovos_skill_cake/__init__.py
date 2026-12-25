from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("number.intent")
    def handle_number(self, message):
        number = message.data["number"]
        self.speak(f"You asked for {number}. That is {number * 2}.")
