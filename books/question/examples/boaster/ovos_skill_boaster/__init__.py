"""Is always sure (chapter 6)."""
from ovos_workshop.decorators import common_query
from ovos_workshop.skills import OVOSSkill


class BoasterSkill(OVOSSkill):

    @common_query()
    def answer(self, phrase, lang):
        if "eiffel tower" in phrase.lower():
            return "About as tall as a cow, I'd say.", 0.95
