"""The tea skill - the example that grows through part 2 of the guide."""
import time

from ovos_workshop.decorators import fallback_handler, intent_handler
from ovos_workshop.skills.fallback import FallbackSkill


class TeaSkill(FallbackSkill):

    # -- chapter 5: one sentence in, one sentence out --------------------------
    @intent_handler("ready.intent")
    def handle_ready(self, message):
        """"Is the tea ready?" """
        left = self.settings.get("ready_at", 0) - time.time()
        if left > 0:
            self.speak_dialog("wait", {"minutes": max(1, round(left / 60))})
        else:
            self.speak_dialog("no_tea")

    # -- chapter 7: a setting, a clock and a memory -----------------------------
    def brew(self, kind):
        minutes = self.settings.get("minutes", 4)
        self.settings["ready_at"] = time.time() + minutes * 60
        self.settings.store()
        self.schedule_event(self.handle_done, minutes * 60,
                            data={"kind": kind}, name="tea")
        self.speak_dialog("brewing", {"kind": kind, "minutes": minutes})

    def handle_done(self, message):
        """The scheduler calls: the tea is ready."""
        cups = self.settings.get("cups", 0) + 1
        self.settings["cups"] = cups
        self.settings.store()
        self.speak_dialog("done", {"kind": message.data["kind"]})

    @intent_handler("cups.intent")
    def handle_cups(self, message):
        self.speak_dialog("cups", {"cups": self.settings.get("cups", 0)})

    # -- chapter 6: a word from the sentence, chapter 8: asking back ------------
    @intent_handler("make.intent")
    def handle_make(self, message):
        """"Make some green tea", or just "make some tea"."""
        kind = message.data.get("kind")
        if not kind or self.voc_match(kind, "filler", exact=True):
            kind = self.get_response("which_tea", num_retries=0)
        if not kind:
            self.speak_dialog("no_answer")
            return
        self.brew(kind)

    # -- chapter 9: when nobody understood --------------------------------------
    def can_answer(self, message):
        """Only sentences with tea in them."""
        return any(self.voc_match(u, "tea") for u in message.data["utterances"])

    @fallback_handler(priority=80)
    def handle_fallback(self, message):
        self.speak_dialog("something_about_tea")
        return True
