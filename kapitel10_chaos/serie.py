"""Kapitel 10: Dieselbe Regel mit vielen Chaos-Seeds prüfen; die Aufnahme bricht mittags ab."""
import os
import sys

from openhab import Items, OpenHABClient

from openhab_replay import ChaosProfile, Player, Recording, Remapper, applyChaos, sliceRecording

client = OpenHABClient(os.environ["OPENHAB_URL"], token=os.environ.get("OPENHAB_TOKEN"))
aufnahme = sliceRecording(Recording.open(sys.argv[1]), endMs=34_000)
ziel = "Test_Wallbox_Freigabe"

for seed in range(1, int(sys.argv[2]) + 1):
    profil = ChaosProfile(seed=seed, undef=0.25, drop=0.1, items=["PV_Leistung"])
    gestoert = applyChaos(aufnahme, profil)
    Items(client).postUpdate(ziel, "OFF")               # jeder Lauf beginnt gleich

    lauf = Player(client, gestoert, Remapper(prefix="Test_"), inputs=["PV_Leistung"],
                  observe=[ziel], speed=20, settle=0.5).run()

    letzter_wert = [e.value for e in gestoert.events()
                    if e.kind == "state_changed" and e.item == "PV_Leistung"][-1]
    befehle = [f"{e.value}@{e.t // 1000}s" for e in lauf.commands(ziel)]
    gefahr = letzter_wert == "UNDEF" and lauf.finalStates[ziel] == "ON"
    print(f"Seed {seed}: Ende {lauf.finalStates[ziel]:<3} bei {letzter_wert:<6} "
          f"{'GEFAHR ' if gefahr else ''}{' '.join(befehle)}")
