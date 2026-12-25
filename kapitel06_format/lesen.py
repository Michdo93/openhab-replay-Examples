"""Kapitel 6: Eine Aufnahme nur mit der Standardbibliothek lesen."""
import json
import sys
import zipfile
from collections import Counter

with zipfile.ZipFile(sys.argv[1]) as archiv:
    manifest = json.loads(archiv.read("manifest.json"))
    zustaende = json.loads(archiv.read("snapshot.json"))["items"]
    print(f"openHAB {manifest['openhabVersion']}, {manifest['eventCount']} Ereignisse")
    print("Rollladen zu Beginn:", zustaende["Wohnzimmer_Rollladen"]["state"])

    befehle = Counter()
    with archiv.open("events.jsonl") as zeilen:
        for zeile in zeilen:                            # eine Zeile = ein Ereignis
            ereignis = json.loads(zeile)
            if ereignis["kind"] == "command":
                befehle[ereignis["item"]] += 1

for item, anzahl in befehle.most_common():
    print(f"{anzahl:>3} Befehle an {item}")
