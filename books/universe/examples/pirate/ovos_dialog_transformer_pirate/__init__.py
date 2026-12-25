"""Everything the assistant says, said by a pirate. The example of chapter 13."""
from ovos_plugin_manager.templates.transformers import DialogTransformer


class PirateTransformer(DialogTransformer):

    def __init__(self, name="ovos-dialog-transformer-pirate", priority=50, config=None):
        super().__init__(name, priority, config)

    def transform(self, dialog, context=None):
        ending = self.config.get("ending", "Arrr!")
        return f"{dialog} {ending}", context
