"""A lamp that glows while the assistant listens. The example of chapter 14."""
from ovos_plugin_manager.templates.phal import PHALPlugin
from ovos_spec_tools.messages import SpecMessage


class LampPlugin(PHALPlugin):

    def __init__(self, bus=None, config=None):
        super().__init__(bus=bus, name="ovos-PHAL-plugin-lamp", config=config)
        self.lit = False
        self.bus.on(SpecMessage.LISTENER_RECORD_STARTED, self.on)
        self.bus.on(SpecMessage.LISTENER_RECORD_ENDED, self.off)

    def on(self, message=None):
        self.light(True)

    def off(self, message=None):
        self.light(False)

    def light(self, lit):
        """Here goes the wire to your lamp: a GPIO pin, a USB light, an LED ring."""
        self.lit = lit
        self.log.info("lamp %s", "on" if lit else "off")

    def shutdown(self):
        self.bus.remove(SpecMessage.LISTENER_RECORD_STARTED, self.on)
        self.bus.remove(SpecMessage.LISTENER_RECORD_ENDED, self.off)
        super().shutdown()
