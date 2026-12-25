#include <openhab/openhab.hpp>
#include <cstdlib>
#include <iostream>

int main() {
    const char* url = std::getenv("OPENHAB_URL");
    const char* token = std::getenv("OPENHAB_TOKEN");
    openhab::OpenHABClient client(url ? url : "http://127.0.0.1:8080", std::nullopt,
                                  std::nullopt, token ? token : "");
    openhab::Items items(client);
    std::cout << "Licht: " << items.getItemState("Wohnzimmer_Licht").get<std::string>() << "\n";

    auto stream = openhab::ItemEvents(client).ItemStateChangedEvent("Wohnzimmer_*");
    items.sendCommand("Wohnzimmer_Dimmer", "30");
    for (int nummer = 0; nummer < 5; ++nummer) {
        auto event = stream.nextEvent(60000);                       // höchstens 60 s warten
        if (!event) break;
        const std::string topic = openhab::str(*event, "topic").substr(14);
        std::cout << topic.substr(0, topic.find('/')) << ": "
                  << openhab::str(*event, "payload.oldValue") << " -> "
                  << openhab::str(*event, "payload.value") << "\n";
    }
}
