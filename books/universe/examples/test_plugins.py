"""The guide's two small plugins: found by OVOS, and doing what the text says."""
from ovos_bus_client.message import Message
from ovos_plugin_manager.dialog_transformers import find_dialog_transformer_plugins
from ovos_plugin_manager.phal import find_phal_plugins
from ovos_utils.fakebus import FakeBus


def test_pirate():
    cls = find_dialog_transformer_plugins()["ovos-dialog-transformer-pirate"]
    assert cls(config={}).transform("It is ten past twelve.", {})[0] == "It is ten past twelve. Arrr!"
    assert cls(config={"ending": "Yo ho!"}).transform("Hello.", {})[0] == "Hello. Yo ho!"


def test_lamp():
    bus = FakeBus()
    lamp = find_phal_plugins()["ovos-PHAL-plugin-lamp"](bus=bus, config={})
    bus.emit(Message("ovos.listener.record.started"))
    assert lamp.lit
    bus.emit(Message("ovos.listener.record.ended"))
    assert not lamp.lit
    bus.emit(Message("recognizer_loop:record_begin"))      # the old name works too
    assert lamp.lit
    lamp.shutdown()
