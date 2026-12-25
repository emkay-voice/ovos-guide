"""The keys skill (chapter 7): a fallback that only takes what it knows about."""
from ovos_workshop.decorators import fallback_handler
from ovos_workshop.skills.fallback import FallbackSkill


class KeysSkill(FallbackSkill):

    def can_answer(self, message):
        return any("keys" in u for u in message.data["utterances"])

    @fallback_handler(priority=50)
    def handle_keys(self, message):
        self.speak("In the fridge. It's always the fridge.")
        return True
