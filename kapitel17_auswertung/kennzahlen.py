"""Kapitel 17: Kennzahlen aus einer Aufnahme berechnen."""
import sys

from openhab_replay import Recording

aufnahme = Recording.open(sys.argv[1])
leistung, seit, wattsekunden, spitze = 0.0, 0, 0.0, 0.0
an_seit, an_dauer = {}, {}

for ereignis in aufnahme.events():
    if ereignis.kind != "state_changed":
        continue
    if ereignis.item == "PV_Leistung" and ereignis.value not in ("NULL", "UNDEF"):
        wattsekunden += leistung * (ereignis.t - seit) / 1000       # alter Wert galt bis jetzt
        leistung, seit = float(ereignis.value.split()[0]), ereignis.t
        spitze = max(spitze, leistung)
    elif ereignis.value == "ON":
        an_seit[ereignis.item] = ereignis.t
    elif ereignis.value == "OFF" and ereignis.item in an_seit:
        dauer = ereignis.t - an_seit.pop(ereignis.item)
        an_dauer[ereignis.item] = an_dauer.get(ereignis.item, 0) + dauer
wattsekunden += leistung * (aufnahme.durationMs - seit) / 1000

print(f"PV-Ertrag {wattsekunden / 3600:.1f} Wh, Spitze {spitze:.0f} W")
for item, dauer in sorted(an_dauer.items(), key=lambda paar: -paar[1]):
    print(f"{item:<20} {dauer / 1000:5.1f} s eingeschaltet")
