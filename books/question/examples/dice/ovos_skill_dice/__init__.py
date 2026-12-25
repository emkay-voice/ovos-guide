"""The dice skill (chapters 1 and 8)."""
import random

from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class DiceSkill(OVOSSkill):

    @intent_handler("roll.intent")
    def handle_roll(self, message):
        self.speak_dialog("rolled", {"number": random.randint(1, 6)})
