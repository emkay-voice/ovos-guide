"""The bus skill (chapter 2)."""
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill


class BusSkill(OVOSSkill):

    @intent_handler("bus.intent")
    def handle_bus(self, message):
        self.speak_dialog("bus")
