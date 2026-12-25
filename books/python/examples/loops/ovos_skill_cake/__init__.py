from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("cake.intent")
    def handle_cake(self, message):
        for kind in ["carrot", "chocolate", "apple"]:
            self.speak(f"There is {kind} cake.")
