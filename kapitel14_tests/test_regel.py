"""Stufe 3: die Regel in einem laufenden Test-openHAB."""
from openhab import Items
from openhab_test_suite import ItemTester

from openhab_replay import Player, Remapper

LADEN = "Test_Wallbox_Freigabe"


def test_wallbox_regel(openhab, tag):
    assert ItemTester(openhab).checkItemIsType(LADEN, "Switch")
    Items(openhab).postUpdate(LADEN, "OFF")
    ergebnis = Player(openhab, tag, Remapper(prefix="Test_"), inputs=["PV_Leistung"],
                      observe=[LADEN], speed=10, settle=1).run()
    assert ergebnis.errors == []
    assert ergebnis.check([{"item": LADEN, "command": "ON", "count": 1},
                           {"item": LADEN, "command": "OFF", "count": 1}]) == []
    assert ItemTester(openhab).checkItemHasState(LADEN, "OFF")
