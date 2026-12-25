"""Kapitel 2: Den Eventstream von openHAB roh mitlesen (Abbruch mit Strg+C)."""
import os

from openhab import Events, OpenHABClient, iterSSEEvents

client = OpenHABClient(os.environ["OPENHAB_URL"], token=os.environ.get("OPENHAB_TOKEN"))
with Events(client).getEvents("openhab/items/*") as stream:
    for event in iterSSEEvents(stream):
        nutzlast = event["payload"]
        print(f"{event['type']:<28} {event['topic']:<45} {nutzlast.get('value')}", flush=True)
