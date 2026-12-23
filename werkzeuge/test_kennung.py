"""Frage 784 (Felix 22.11.2026): Die Werkzeuge melden sich fremden Servern neutral."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "recherche" / "koeln-wartezeit"))
import archivsicherung  # noqa: E402
import messen  # noqa: E402
import wortlaut_vorschlag  # noqa: E402
import zeitstempel  # noqa: E402

VERRAET = ("felix", "lind", "festgehalten", "wettbuch", "github", "http", "@")


def _ist_neutral(kennung):
    return bool(kennung) and not any(wort in kennung.lower() for wort in VERRAET)


def test_archivsicherung_sendet_neutrale_kennung(monkeypatch, tmp_path):
    gesehen = []

    def sichern(sitzung, wid, url, tabelle):
        gesehen.append(sitzung.headers["User-Agent"])
        return {"id": wid, "status": "fehler", "archiv": ""}

    monkeypatch.setattr(archivsicherung, "beleg_sichern", sichern)
    archivsicherung.main([str(tmp_path), "--beleg", "x-1", "https://example.org", "--beleg-tabelle", str(tmp_path / "b.csv")])
    assert _ist_neutral(gesehen[0]), gesehen[0]


def test_messung_sendet_neutrale_kennung(monkeypatch):
    gesehen = []

    def oeffnen(anfrage, timeout):
        gesehen.append(anfrage.get_header("User-agent"))
        raise OSError("kein Netz im Test")

    monkeypatch.setattr(messen.urllib.request, "urlopen", oeffnen)
    with pytest.raises(OSError):
        messen.fetch_feed("https://example.org")
    assert _ist_neutral(gesehen[0]), gesehen[0]


def test_wortlaut_vorschlag_hat_neutrale_kennung():
    assert _ist_neutral(wortlaut_vorschlag.UA), wortlaut_vorschlag.UA


def test_zeitstempel_hat_neutrale_kennung():
    assert _ist_neutral(zeitstempel.UA), zeitstempel.UA
