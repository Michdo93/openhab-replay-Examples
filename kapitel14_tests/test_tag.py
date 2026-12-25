"""Stufe 2: die ganze Anwendung mit einem aufgezeichneten Tag, ohne openHAB."""
import pytest
from ladesteuerung import betreibe

from openhab_replay import ChaosProfile, ReplaySource, applyChaos

LADEN = "Wallbox_Freigabe"


def spiele(aufnahme):
    with ReplaySource(aufnahme, speed=0) as quelle:         # so schnell wie möglich
        betreibe(quelle, melden=lambda *_, **__: None)
        return quelle.result


def test_normaler_tag(tag):
    assert spiele(tag).check([
        {"item": LADEN, "command": "ON", "count": 1},
        {"item": LADEN, "command": "OFF", "count": 1, "after": 40_000},
        {"item": LADEN, "state": "OFF"}]) == []


def test_sensor_faellt_mittags_aus(tag):
    gestoert = applyChaos(tag, ChaosProfile.parse("outage=26s+20s,items=PV_Leistung"))
    aus = spiele(gestoert).commands(LADEN, "OFF")
    assert 26_000 < aus[0].t < 40_000                       # der Watchdog hat abgeschaltet


@pytest.mark.parametrize("seed", range(25))
def test_laedt_nie_ohne_messwert(tag, seed):
    profil = ChaosProfile(seed=seed, undef=0.3, drop=0.2, jitterMs=1500, items=["PV_Leistung"])
    gestoert = applyChaos(tag, profil)
    befehle = spiele(gestoert).commands(LADEN)
    letzter = [e.value for e in gestoert.events()
               if e.item == "PV_Leistung" and e.kind == "state_updated"][-1]
    if letzter == "UNDEF" and befehle:
        assert befehle[-1].value == "OFF"
