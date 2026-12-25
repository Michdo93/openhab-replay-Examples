import io.github.michdo93.openhab.*
import kotlinx.coroutines.flow.take
import kotlinx.coroutines.runBlocking

fun main() = runBlocking {
    val client = OpenHABClient(System.getenv("OPENHAB_URL"),
                               token = System.getenv("OPENHAB_TOKEN"))
    val items = Items(client)
    println("Licht: ${items.getItemState("Wohnzimmer_Licht")}")

    val stream = ItemEvents(client).ItemStateChangedEvent("Wohnzimmer_*")
    items.sendCommand("Wohnzimmer_Dimmer", "30")
    stream.events().take(5).collect { event ->
        val name = event["topic"].toString().split("/")[2]
        val alt = Json.get(event, "payload", "oldValue")
        println("$name: $alt -> ${Json.get(event, "payload", "value")}")
    }
}
