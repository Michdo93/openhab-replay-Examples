# openhab-replay – Beispiele zum Buch

Begleit-Repository zum Buch **„openhab-replay – Smart-Home-Ereignisse aufzeichnen, abspielen und testen“** von Michael Christian Dörflinger.

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-Michdo93-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/Michdo93)

Das Werkzeug selbst liegt unter [github.com/Michdo93/openhab-replay](https://github.com/Michdo93/openhab-replay).

## Voraussetzungen

- Python 3.9 oder neuer
- für die Kapitel 2 bis 5, 8 bis 10 und Teile von 13 bis 15: ein **Test-openHAB 5**, nicht das System, das Ihr Haus steuert
- für alle anderen Kapitel genügen die mitgelieferten Aufnahmen

## Einrichten

```bash
git clone https://github.com/Michdo93/openhab-replay-Examples.git
cd openhab-replay-Examples
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp openhab.env.example openhab.env      # Adresse und Token eintragen
source openhab.env
```

Den Inhalt von `openhab-conf` in den Konfigurationsordner der Testinstanz kopieren (Paketinstallation: `/etc/openhab`). Alle Items sind virtuell. Das Thing braucht das Network Binding, `inmemory.persist` den Persistence-Dienst In Memory.

Ohne openHAB lässt sich sofort ausprobieren:

```bash
openhab-replay show aufnahmen/tag.ohreplay --kinds command
python kapitel13_connect/ladesteuerung.py aufnahmen/tag.ohreplay
pytest kapitel14_tests
```

## Inhalt

| Ordner | Inhalt |
|---|---|
| `openhab-conf` | Items, Regel, Thing und Persistence des Übungshauses (Kapitel 3) |
| `werkzeuge` | einen Tag simulieren, Testfassung einer Regel erzeugen |
| `aufnahmen` | `tag.ohreplay` (ein Tag in einer Minute), `klein.ohreplay` |
| `regeln` | die Wallbox-Regel in drei Fassungen (Kapitel 9 und 10) |
| `kapitel02_ereignisse` | Eventstream mitlesen |
| `kapitel06_format` | Aufnahme nur mit der Standardbibliothek lesen |
| `kapitel09_regeln` | Erwartungen für den Regeltest |
| `kapitel10_chaos` | Störprofil, Testserie mit vielen Seeds |
| `kapitel12_sprachen` | dasselbe Programm in Python, Node.js, Browser, Java, Kotlin, C, C++ und C# |
| `kapitel13_connect` | Ladesteuerung, die mit Aufnahme und openHAB läuft |
| `kapitel14_tests` | Tests auf drei Stufen |
| `kapitel15_flugschreiber` | dauerhaft aufzeichnen, systemd-Dienst |
| `kapitel16_dashboard` | Dashboard im Browser (am echten openHAB: Datei nach `html` kopieren und `/static/index.html?openhab=http://openhab:8080` öffnen; CORS allein genügt nicht, weil openHAB es für `/rest/events` nicht freigibt) |
| `kapitel17_auswertung` | Kennzahlen, Schwellen vergleichen |

Die Client-Bibliotheken für `kapitel12_sprachen`: [Übersicht](https://github.com/Michdo93/openHAB-REST-API-Client-Libraries). Node.js: `npm install nodejs-openhab-rest-client`, C und C++: `cmake -B build && cmake --build build`, C#: `dotnet run`.

## Lizenz

[MIT](LICENSE)
