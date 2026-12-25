"""Gemeinsame Vorbereitung der Tests in Kapitel 14."""
import os
import pathlib
import sys

import pytest

from openhab_replay import Recording

WURZEL = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(WURZEL / "kapitel13_connect"))


@pytest.fixture(scope="session")
def tag():
    return Recording.open(WURZEL / "aufnahmen" / "tag.ohreplay")


@pytest.fixture(scope="session")
def openhab():
    """Ein laufendes Test-openHAB; ohne OPENHAB_URL werden diese Tests übersprungen."""
    from openhab import OpenHABClient
    if not os.environ.get("OPENHAB_URL"):
        pytest.skip("OPENHAB_URL ist nicht gesetzt")
    client = OpenHABClient(os.environ["OPENHAB_URL"], token=os.environ.get("OPENHAB_TOKEN"))
    if not client.isLoggedIn:
        pytest.skip("openHAB ist nicht erreichbar")
    return client
