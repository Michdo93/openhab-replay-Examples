"""Kapitel 13: Eine Ladesteuerung, die nicht weiß, ob openHAB läuft oder eine Aufnahme.

    python ladesteuerung.py ../aufnahmen/tag.ohreplay      # Aufnahme
    python ladesteuerung.py http://127.0.0.1:8080          # echtes openHAB
"""
import sys

from openhab_replay import connect

EIN, AUS = 2000.0, 500.0            # Watt
STILLE_MS = 12_000                  # so lange darf der Sensor schweigen


class Ladesteuerung:
    """Reine Entscheidung ohne Netzwerk: Ereignis hinein, Befehl (oder None) heraus."""

    def __init__(self, laeuft=False):
        self.laeuft = laeuft
        self.letzter_messwert = 0

    def verarbeite(self, ereignis):
        if ereignis.kind == "tick":                     # Zeit vergeht, kein Messwert
            if self.laeuft and ereignis.t - self.letzter_messwert > STILLE_MS:
                return self._schalte(False)
            return None
        if ereignis.value in ("UNDEF", "NULL"):
            return self._schalte(False)
        self.letzter_messwert = ereignis.t
        leistung = float(ereignis.value.split()[0])
        if leistung > EIN:
            return self._schalte(True)
        if leistung < AUS:
            return self._schalte(False)
        return None

    def _schalte(self, an):
        if an == self.laeuft:
            return None
        self.laeuft = an
        return "ON" if an else "OFF"


def betreibe(quelle, melden=print):
    steuerung = Ladesteuerung(quelle.getItemState("Wallbox_Freigabe") == "ON")
    for ereignis in quelle.events(kinds="state_updated", items="PV_Leistung", tickMs=1000):
        befehl = steuerung.verarbeite(ereignis)
        if befehl:
            quelle.sendCommand("Wallbox_Freigabe", befehl)
            melden(f"{ereignis.t / 1000:6.1f} s  {ereignis.value or 'Sensor schweigt':<16} "
                   f"-> Wallbox {befehl}", flush=True)


if __name__ == "__main__":
    ziel = sys.argv[1] if len(sys.argv) > 1 else None   # sonst entscheidet OPENHAB_URL
    with connect(ziel, speed=20) as quelle:
        try:
            betreibe(quelle)
        except KeyboardInterrupt:
            pass
