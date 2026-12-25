import io.github.michdo93.openhab.*;
import java.util.Map;

public class Wache {
    public static void main(String[] args) {
        OpenHABClient client = new OpenHABClient(System.getenv("OPENHAB_URL"), null, null,
                System.getenv("OPENHAB_TOKEN"));
        Items items = new Items(client);
        System.out.println("Licht: " + items.getItemState("Wohnzimmer_Licht"));

        ItemEvents events = new ItemEvents(client);
        try (SSEConnection stream = events.ItemStateChangedEvent("Wohnzimmer_*")) {
            items.sendCommand("Wohnzimmer_Dimmer", "30");
            int nummer = 0;
            for (Map<String, Object> event : stream.events()) {
                String name = Json.str(event, "topic").split("/")[2];
                System.out.println(name + ": " + Json.str(event, "payload", "oldValue")
                        + " -> " + Json.str(event, "payload", "value"));
                if (++nummer == 5) break;
            }
        }
    }
}
