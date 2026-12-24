"""The secret agent: it answers a knock on the bus - and only the right password."""
from ovos_workshop.decorators import intent_handler
from ovos_workshop.skills import OVOSSkill

PASSWORD = "banana"


class AgentSkill(OVOSSkill):

    def initialize(self):
        self.add_event("agent.knock", self.handle_knock)

    def handle_knock(self, message):
        """Somebody sent agent.knock on the bus."""
        if message.data.get("password") == PASSWORD:
            self.speak("Welcome, agent. The biscuits are in the blue box.")
        else:
            self.speak("I am just a normal computer. Go away.")

    @intent_handler("agent.intent")
    def handle_agent(self, message):
        """Somebody asked out loud."""
        self.speak("Secret agent? Me? No no no.")
