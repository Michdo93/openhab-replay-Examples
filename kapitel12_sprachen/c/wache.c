#include <openhab/openhab.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(void) {
    openhab_client_t *client = openhab_client_new(getenv("OPENHAB_URL"),
                                                  .token = getenv("OPENHAB_TOKEN"));
    cJSON *antwort = openhab_items_getItemState(client, "Wohnzimmer_Licht");
    printf("Licht: %s\n", cJSON_GetStringValue(antwort));
    cJSON_Delete(antwort);

    openhab_sse_t *stream =
        openhab_item_events_ItemStateChangedEvent(client, "Wohnzimmer_*");
    cJSON_Delete(openhab_items_sendCommand(client, "Wohnzimmer_Dimmer", "30"));
    for (int nummer = 0; nummer < 5; nummer++) {
        cJSON *event = openhab_sse_next_event(stream, 60000, 0);   /* höchstens 60 s */
        if (!event) break;
        char name[128] = "";
        sscanf(openhab_json_str(event, "topic"), "openhab/items/%127[^/]", name);
        const cJSON *payload = cJSON_GetObjectItem(event, "payload");
        printf("%s: %s -> %s\n", name, openhab_json_str(payload, "oldValue"),
               openhab_json_str(payload, "value"));
        cJSON_Delete(event);
    }
    openhab_sse_close(stream);
    openhab_client_destroy(client);
    return 0;
}
