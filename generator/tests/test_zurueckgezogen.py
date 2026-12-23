"""GU-RZ (Felix 761, 20.11.2026): Eine öffentliche Wette wird nie still gelöscht.
Ziehen wir sie zurück, bleibt sie stehen mit sichtbarem Status „von uns zurückgezogen am …, weil …“."""
from datetime import date
from pathlib import Path

from wettbuch import bewerten, lesen, pruefen, seiten

GRUND = "Die Quelle nennt keinen Termin; der zitierte Satz steht dort nicht."


def _zurueckziehen(buch: Path, grund: str = GRUND) -> None:
    p = buch / "wetten" / "test-2025-001.md"
    roh = p.read_text(encoding="utf-8")
    roh = roh.replace("\naufgeloest_am: null",
                      f"\nzurueckgezogen:\n  am: 2026-11-20\n  grund: \"{grund}\"\naufgeloest_am: null", 1)
    p.write_text(roh, encoding="utf-8")


def test_zurueckgezogene_wette_ist_gueltig(buch: Path):
    _zurueckziehen(buch)
    assert pruefen.buch_pruefen(lesen.buch_lesen(buch)) == []


def test_zurueckgezogen_ohne_grund_ist_fehler(buch: Path):
    b = lesen.buch_lesen(buch)
    b["wetten"][0]["zurueckgezogen"] = {"am": date(2026, 11, 20), "grund": "  "}
    assert [(f.feld) for f in pruefen.buch_pruefen(b)] == ["zurueckgezogen.grund"]


def test_zurueckgezogen_ohne_datum_ist_fehler(buch: Path):
    b = lesen.buch_lesen(buch)
    b["wetten"][0]["zurueckgezogen"] = {"grund": GRUND}
    assert [(f.feld) for f in pruefen.buch_pruefen(b)] == ["zurueckgezogen.am"]


def test_zurueckgezogen_muss_mapping_sein(buch: Path):
    b = lesen.buch_lesen(buch)
    b["wetten"][0]["zurueckgezogen"] = "ja"
    assert [(f.feld) for f in pruefen.buch_pruefen(b)] == ["zurueckgezogen"]


def test_zurueckgezogen_und_ausgang_schliessen_sich_aus(buch: Path):
    b = lesen.buch_lesen(buch)
    w = b["wetten"][0]
    w["zurueckgezogen"] = {"am": date(2026, 11, 20), "grund": GRUND}
    w["ausgang"], w["aufgeloest_am"], w["beleg_ausgang"] = 1, date(2026, 11, 20), "https://example.org/b"
    assert "zurueckgezogen" in [f.feld for f in pruefen.buch_pruefen(b)]


def test_zurueckgezogen_wird_nicht_gewertet():
    w = {"typ": "ja_nein", "ausgang": None, "zurueckgezogen": {"am": date(2026, 11, 20), "grund": GRUND},
         "prognosen": [{"von": "Stadt Test", "wert": 1.0}], "vermerke": [{"am": date(2026, 10, 9), "text": "x"}]}
    b = bewerten.wette_bewerten(w)
    assert b["status"] == "zurueckgezogen"
    assert b["zuletzt_gesucht"] is None
    assert b["scores"] == {"Stadt Test": None}


def test_wettenseite_zeigt_status_und_grund(buch: Path, tmp_path: Path):
    _zurueckziehen(buch)
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="2026-11-20 20:00")
    html = (aus / "wette" / "test-2025-001.html").read_text(encoding="utf-8")
    assert "von uns zurückgezogen" in html
    assert "20.11.2026" in html
    assert "Die Quelle nennt keinen Termin" in html
    assert "Das Haus wird Ende Oktober fertig." in html  # Zitat bleibt sichtbar
    index = (aus / "index.html").read_text(encoding="utf-8")
    assert "test-2025-001" in index and "von uns zurückgezogen" in index


def test_englisch_zeigt_withdrawn(buch: Path, tmp_path: Path):
    _zurueckziehen(buch)
    bm = buch / "BUCH.md"
    bm.write_text(bm.read_text(encoding="utf-8").replace("format: v1", "format: v1\nsprache: en", 1), encoding="utf-8")
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="2026-11-20 20:00")
    html = (aus / "wette" / "test-2025-001.html").read_text(encoding="utf-8")
    assert "withdrawn by us" in html
