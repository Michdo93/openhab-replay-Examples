"""Spielt einen Tag im Übungshaus im Zeitraffer durch (eine Minute).

Das Programm meldet Messwerte per postUpdate wie ein Gerät und drückt Schalter per
sendCommand wie ein Mensch. So gibt es ohne jede Hardware etwas aufzuzeichnen.
"""
import os
import sys
import time

from openhab import Items, OpenHABClient

URL = os.environ.get("OPENHAB_URL", "http://127.0.0.1:8080")
items = Items(OpenHABClient(URL, token=os.environ.get("OPENHAB_TOKEN")))
TEMPO = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0        # 2 = doppelt so schnell

M, B = items.postUpdate, items.sendCommand                      # Messwert, Befehl
TAG = [  # Sekunde, Art, Item, Wert
    (0, M, "PV_Leistung", "0 W"), (0, M, "Wohnzimmer_Temperatur", "19.5 °C"),
    (0, M, "Wohnzimmer_Fenster", "CLOSED"), (0, M, "Flur_Bewegung", "OFF"),
    (1, B, "Wohnzimmer_Licht", "OFF"), (1, B, "Wallbox_Freigabe", "OFF"),
    (1, M, "Anwesenheit_Anna", "ON"), (1, B, "Wohnzimmer_Musik", "PAUSE"),
    (3, M, "Flur_Bewegung", "ON"), (4, B, "Wohnzimmer_Rollladen", "UP"),
    (5, M, "Flur_Bewegung", "OFF"), (6, B, "Wohnzimmer_Licht", "ON"),
    (7, M, "PV_Leistung", "350 W"), (9, B, "Wohnzimmer_Musik", "PLAY"),
    (10, M, "PV_Leistung", "900 W"), (12, B, "Wohnzimmer_Licht", "OFF"),
    (13, M, "PV_Leistung", "1650 W"), (15, M, "Wohnzimmer_Temperatur", "20.5 °C"),
    (16, M, "PV_Leistung", "2300 W"), (18, M, "PV_Leistung", "1750 W"),     # Wolke
    (20, M, "PV_Leistung", "2650 W"), (21, M, "Tuer_Code", "4711"),
    (22, M, "PV_Leistung", "1900 W"), (24, M, "PV_Leistung", "3100 W"),     # Wolke
    (26, M, "Wohnzimmer_Fenster", "OPEN"), (28, M, "PV_Leistung", "3400 W"),
    (30, M, "Wohnzimmer_Temperatur", "21.5 °C"), (31, B, "Wohnzimmer_Musik", "PAUSE"),
    (32, M, "PV_Leistung", "2800 W"), (34, M, "Wohnzimmer_Fenster", "CLOSED"),
    (36, M, "PV_Leistung", "1400 W"), (38, M, "Anwesenheit_Anna", "OFF"),
    (40, M, "PV_Leistung", "750 W"), (43, M, "PV_Leistung", "420 W"),
    (45, B, "Wohnzimmer_Dimmer", "60"), (47, M, "Flur_Bewegung", "ON"),
    (48, M, "PV_Leistung", "180 W"), (49, M, "Flur_Bewegung", "OFF"),
    (51, B, "Wohnzimmer_Rollladen", "DOWN"), (53, M, "PV_Leistung", "0 W"),
    (55, B, "Wohnzimmer_Dimmer", "OFF"), (57, M, "Wohnzimmer_Temperatur", "20.5 °C"),
]

start = time.monotonic()
for sekunde, senden, item, wert in TAG:
    time.sleep(max(0, start + sekunde / TEMPO - time.monotonic()))
    antwort = senden(item, wert)
    if isinstance(antwort, dict) and "error" in antwort:
        print(f"{item}: {antwort['error']}", file=sys.stderr)
print(f"{len(TAG)} Ereignisse in {time.monotonic() - start:.0f} s")
