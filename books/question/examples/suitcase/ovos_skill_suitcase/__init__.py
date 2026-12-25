"""The suitcase skill (chapter 3)."""
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills.converse import ConversationalSkill


class SuitcaseSkill(ConversationalSkill):
    case = None                     # no suitcase is open

    @intent_handler("pack.intent")
    def handle_pack(self, message):
        self.case = []
        self.speak_dialog("first", expect_response=True)

    def can_converse(self, message):
        """Is this one for me?"""
        return self.case is not None

    def converse(self, message):
        said = message.data["utterances"][0]
        if self.voc_match(said, "done", exact=True):
            self.speak_dialog("closed", {"things": ", ".join(self.case) or "nothing at all"})
            self.case = None
        else:
            self.case.append(said)
            self.speak_dialog("packed", {"thing": said}, expect_response=True)
