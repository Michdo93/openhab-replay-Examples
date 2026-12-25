"""Kapitel 17: Welche Schwellen passen? Alle Kombinationen an einem Tag ausprobieren."""
import sys

from openhab_replay import Recording, ReplaySource

AUTO = 1400                         # Watt, mit denen das Auto lädt
aufnahme = Recording.open(sys.argv[1])
print("  ein   aus   Schaltungen   Ladezeit   Netzbezug")

for ein in (1500, 2000, 2500, 3000):
    for aus in (500, 1000, 2000):
        if aus > ein:
            continue
        laeuft, schaltungen, ladezeit, bezug = False, 0, 0, 0.0
        leistung, seit = 0.0, 0
        with ReplaySource(aufnahme, speed=0) as quelle:
            for ereignis in quelle.events(kinds="state_changed", items="PV_Leistung"):
                if laeuft:
                    dauer = ereignis.t - seit
                    ladezeit += dauer
                    bezug += max(0, AUTO - leistung) * dauer / 3_600_000
                leistung, seit = float(ereignis.value.split()[0]), ereignis.t
                soll = leistung > ein or (laeuft and leistung >= aus)
                schaltungen += soll != laeuft
                laeuft = soll
        print(f"{ein:>5} {aus:>5} {schaltungen:>13} {ladezeit / 1000:>8.1f} s {bezug:>8.2f} Wh")
