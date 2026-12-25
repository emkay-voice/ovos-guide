"""The know-all (chapter 7): a fallback that never says no."""
from ovos_workshop.decorators import fallback_handler
from ovos_workshop.skills.fallback import FallbackSkill


class KnowallSkill(FallbackSkill):

    def can_answer(self, message):
        return True

    @fallback_handler(priority=4)
    def handle_anything(self, message):
        self.speak("Forty-two.")
        return True
