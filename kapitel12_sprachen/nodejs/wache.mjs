import { OpenHABClient, Items, ItemEvents, iterSSEEvents } from "nodejs-openhab-rest-client";

const client = new OpenHABClient(process.env.OPENHAB_URL, null, null,
                                 process.env.OPENHAB_TOKEN);
await client.ready;
const items = new Items(client);
console.log("Licht:", await items.getItemState("Wohnzimmer_Licht"));

const stream = await new ItemEvents(client).ItemStateChangedEvent("Wohnzimmer_*");
await items.sendCommand("Wohnzimmer_Dimmer", "30");
let nummer = 0;
for await (const { topic, payload } of iterSSEEvents(stream)) {
  console.log(`${topic.split("/")[2]}: ${payload.oldValue} -> ${payload.value}`);
  if (++nummer === 5) break;
}
