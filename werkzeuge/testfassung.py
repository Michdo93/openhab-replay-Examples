"""Erzeugt aus einer Regel eine Testfassung, die nur Test_-Items benutzt.

    python werkzeuge/testfassung.py regeln/wallbox_v1.rules

Item-Namen, die in conf/items stehen, und die Namen der Regeln bekommen das Präfix Test_.
Das Ergebnis landet als test_<name>.rules in $OPENHAB_CONF/rules.
"""
import os
import pathlib
import re
import sys

KONFIGURATION = pathlib.Path(os.environ.get("OPENHAB_CONF", "/etc/openhab"))
ITEMZEILE = re.compile(r"^\s*(?:Group|Switch|Contact|Dimmer|Color|Rollershutter|Player|Number|"
                       r"String|DateTime|Location|Image)\S*\s+(\w+)", re.MULTILINE)


def bekannte_items():
    namen = set()
    for datei in (KONFIGURATION / "items").glob("*.items"):
        namen.update(ITEMZEILE.findall(datei.read_text(encoding="utf-8")))
    return {name for name in namen if not name.startswith("Test_")}


def testfassung(regel, items):
    regel = re.sub(r"\b\w+\b", lambda t: f"Test_{t[0]}" if t[0] in items else t[0], regel)
    return re.sub(r'^rule "', 'rule "Test: ', regel, flags=re.MULTILINE)


if __name__ == "__main__":
    quelle = pathlib.Path(sys.argv[1])
    stamm = quelle.stem.split("_v")[0]          # wallbox_v1 und wallbox_v2 ersetzen einander
    ziel = KONFIGURATION / "rules" / f"test_{stamm}.rules"
    ziel.write_text(testfassung(quelle.read_text(encoding="utf-8"), bekannte_items()),
                    encoding="utf-8")
    print(f"{quelle} -> {ziel}")
