"""Eine Anwendung testen, die nur eine openHAB-Adresse kennt."""
from openhab import Items, OpenHABClient
from openhab_test_suite import ItemTester

from openhab_replay import ReplayServer


def abends_alles_aus(url):
    """Die Anwendung unter Test: schaltet alle Lichter aus, die noch an sind."""
    items = Items(OpenHABClient(url))
    for item in items.getItems(type="Dimmer") + items.getItems(type="Switch"):
        if "gLichter" in item["groupNames"] and item["state"] not in ("OFF", "0", "NULL"):
            items.sendCommand(item["name"], "OFF")


def test_abends_alles_aus(tag):
    with ReplayServer(tag, speed=0, endMs=50_000, waitForClient=False) as server:
        assert server.join(timeout=5)                       # Aufnahme bis Sekunde 50
        assert server.simulation.state("Wohnzimmer_Dimmer") == "60"
        abends_alles_aus(server.url)
        befehle = {e.item: e.value for e in server.result.commands()}
        assert befehle == {"Wohnzimmer_Dimmer": "OFF", "Flur_Licht": "OFF"}
        assert ItemTester(OpenHABClient(server.url)).checkItemHasState("gLichter", "OFF")
