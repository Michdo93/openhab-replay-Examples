using OpenHABRestClient;

using var client = new OpenHABClient(
    Environment.GetEnvironmentVariable("OPENHAB_URL")!,
    token: Environment.GetEnvironmentVariable("OPENHAB_TOKEN"));
var items = new Items(client);
Console.WriteLine($"Licht: {items.GetItemState("Wohnzimmer_Licht").Str()}");

using var stream = new ItemEvents(client).ItemStateChangedEvent("Wohnzimmer_*");
items.SendCommand("Wohnzimmer_Dimmer", "30");
var nummer = 0;
await foreach (var e in stream.EventsAsync())
{
    var name = e.Str("topic")!.Split('/')[2];
    var (alt, neu) = (e.Str("payload.oldValue"), e.Str("payload.value"));
    Console.WriteLine($"{name}: {alt} -> {neu}");
    if (++nummer == 5) break;
}
