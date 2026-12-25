"""Knows how tall towers are (chapter 6)."""
from ovos_workshop.decorators import common_query
from ovos_workshop.skills import OVOSSkill


class TowerSkill(OVOSSkill):

    @common_query()
    def answer(self, phrase, lang):
        if "eiffel tower" in phrase.lower():
            return "The Eiffel Tower is 330 metres tall.", 0.8
