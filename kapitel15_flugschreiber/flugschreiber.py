"""Kapitel 15: Dauerhaft aufzeichnen, alte Aufnahmen löschen.

    python flugschreiber.py /var/lib/flugschreiber --stunden 24 --behalten 14
"""
import argparse
import os
import pathlib
import signal
import time

from openhab import OpenHABClient

from openhab_replay import Recorder

parser = argparse.ArgumentParser()
parser.add_argument("ordner", type=pathlib.Path)
parser.add_argument("--stunden", type=float, default=24, help="Länge einer Aufnahme")
parser.add_argument("--behalten", type=float, default=14, help="Tage bis zum Löschen")
optionen = parser.parse_args()
optionen.ordner.mkdir(parents=True, exist_ok=True)

client = OpenHABClient(os.environ["OPENHAB_URL"], token=os.environ.get("OPENHAB_TOKEN"))
recorder = Recorder(client, exclude=["group:gPrivat"])      # nichts Privates auf die Platte
beenden = False


def anhalten(*_):
    global beenden
    beenden = True
    recorder.stop()                                         # Aufnahme sauber abschließen


signal.signal(signal.SIGTERM, anhalten)
signal.signal(signal.SIGINT, anhalten)

while not beenden:
    datei = optionen.ordner / time.strftime("haus_%Y-%m-%d_%H%M%S.ohreplay")
    recorder.record(datei, durationMs=int(optionen.stunden * 3_600_000))
    print(f"{datei.name}: {datei.stat().st_size / 1024:.0f} KiB", flush=True)

    grenze = time.time() - optionen.behalten * 86_400
    for alt in optionen.ordner.glob("haus_*.ohreplay"):
        if alt.stat().st_mtime < grenze:
            alt.unlink()
            print(f"{alt.name} gelöscht", flush=True)
