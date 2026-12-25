import os

from openhab import ItemEvents, Items, OpenHABClient, iterSSEEvents

client = OpenHABClient(os.environ["OPENHAB_URL"], token=os.environ.get("OPENHAB_TOKEN"))
items = Items(client)
print("Licht:", items.getItemState("Wohnzimmer_Licht"))

with ItemEvents(client).ItemStateChangedEvent("Wohnzimmer_*") as stream:
    items.sendCommand("Wohnzimmer_Dimmer", "30")
    for nummer, event in enumerate(iterSSEEvents(stream), 1):
        name = event["topic"].split("/")[2]
        print(f"{name}: {event['payload']['oldValue']} -> {event['payload']['value']}")
        if nummer == 5:
            break
