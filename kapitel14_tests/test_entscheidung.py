"""Stufe 1: nur die Entscheidung, ohne Aufnahme und ohne Netzwerk."""
import pytest
from ladesteuerung import Ladesteuerung

from openhab_replay import Event


def messwert(watt, t=0):
    return Event(kind="state_updated", t=t, item="PV_Leistung", value=f"{watt} W")


@pytest.mark.parametrize("laeuft, watt, erwartet", [
    (False, 2001, "ON"), (False, 2000, None), (True, 1200, None), (True, 499, "OFF")])
def test_hysterese(laeuft, watt, erwartet):
    assert Ladesteuerung(laeuft).verarbeite(messwert(watt)) == erwartet


def test_schweigender_sensor():
    steuerung = Ladesteuerung()
    assert steuerung.verarbeite(messwert(2500, t=1000)) == "ON"
    assert steuerung.verarbeite(Event(kind="tick", t=12_000)) is None
    assert steuerung.verarbeite(Event(kind="tick", t=14_000)) == "OFF"
