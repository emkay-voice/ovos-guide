from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class CakeSkill(OVOSSkill):

    @intent_handler("share.intent")
    def handle_share(self, message):
        answer = share(self, 14, 6)
        self.speak(f"Everyone gets {answer}.")


def share(skill, cakes, people):
    each = cakes // people
    left = cakes % people
    return f"{each} each, and {left} left over"
