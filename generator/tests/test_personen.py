# generator/tests/test_personen.py
"""Bürgermeister-Bilanzseiten (GB1, Felix 16.11.2026): Kopffeld `person` und PERSONEN.yaml."""
from pathlib import Path

from wettbuch import bewerten, lesen, personen, pruefen, seiten
from conftest import WETTE_OK


def _wette(id_: str, ausgang="null", person: str | None = None, beleg="null", am="null") -> str:
    text = WETTE_OK.replace("id: test-2025-001", f"id: {id_}")
    text = text.replace("ausgang: null", f"ausgang: {ausgang}", 1)
    text = text.replace("aufgeloest_am: null", f"aufgeloest_am: {am}")
    text = text.replace("beleg_ausgang: null", f"beleg_ausgang: {beleg}")
    if person:
        text = text.replace("vermerke: []", f"vermerke: []\n{person}")
    return text


def _schreib(buch: Path, id_: str, **kw) -> None:
    (buch / "wetten" / f"{id_}.md").write_text(_wette(id_, **kw), encoding="utf-8")


PERSON_KOPF = "person:\n  name: Erika Muster\n  amt: Oberbürgermeisterin"
ZUORDNUNG = """zuordnungen:
  - id: test-2025-001
    name: Erika Muster
    amt: Oberbürgermeisterin
    zugeordnet_am: 2026-11-16
"""


def test_buch_ohne_personen_bleibt_wie_bisher(buch: Path):
    b = lesen.buch_lesen(buch)
    assert b["zuordnungen"] == []
    assert pruefen.buch_pruefen(b) == []
    assert personen.sammeln(bewerten.buch_bewerten(b)["wetten"]) == []


def test_kopffeld_person_wird_gelesen_und_geprueft(buch: Path):
    _schreib(buch, "test-2025-002", person=PERSON_KOPF)
    b = lesen.buch_lesen(buch)
    assert pruefen.buch_pruefen(b) == []
    w = next(w for w in b["wetten"] if w["id"] == "test-2025-002")
    assert personen.person_von(w) == {"name": "Erika Muster", "amt": "Oberbürgermeisterin"}


def test_kopffeld_person_ohne_amt_ist_fehler(buch: Path):
    _schreib(buch, "test-2025-002", person="person:\n  name: Erika Muster")
    fehler = pruefen.buch_pruefen(lesen.buch_lesen(buch))
    assert any(f.feld == "person.amt" for f in fehler)


def test_kopffeld_person_als_text_ist_fehler(buch: Path):
    _schreib(buch, "test-2025-002", person="person: Erika Muster")
    fehler = pruefen.buch_pruefen(lesen.buch_lesen(buch))
    assert any(f.feld == "person" for f in fehler)


def test_personen_datei_ordnet_alte_wette_zu_ohne_sie_zu_aendern(buch: Path):
    vorher = (buch / "wetten" / "test-2025-001.md").read_text(encoding="utf-8")
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG, encoding="utf-8")
    b = lesen.buch_lesen(buch)
    assert pruefen.buch_pruefen(b) == []
    assert personen.person_von(b["wetten"][0])["name"] == "Erika Muster"
    assert (buch / "wetten" / "test-2025-001.md").read_text(encoding="utf-8") == vorher


def test_personen_datei_mit_unbekannter_id_ist_fehler(buch: Path):
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG.replace("test-2025-001", "test-2025-999"), encoding="utf-8")
    fehler = pruefen.buch_pruefen(lesen.buch_lesen(buch))
    assert any(f.datei == "PERSONEN.yaml" and "test-2025-999" in f.text for f in fehler)


def test_personen_datei_doppelte_id_und_fehlendes_datum_sind_fehler(buch: Path):
    doppelt = ZUORDNUNG + ZUORDNUNG.split("\n", 1)[1].replace("    zugeordnet_am: 2026-11-16\n", "")
    (buch / "PERSONEN.yaml").write_text(doppelt, encoding="utf-8")
    texte = [f"{f.feld}: {f.text}" for f in pruefen.buch_pruefen(lesen.buch_lesen(buch))]
    assert any("doppelt" in t for t in texte)
    assert any("zugeordnet_am" in t for t in texte)


def test_kopf_und_datei_fuer_dieselbe_wette_ist_fehler(buch: Path):
    _schreib(buch, "test-2025-002", person=PERSON_KOPF)
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG.replace("test-2025-001", "test-2025-002"), encoding="utf-8")
    fehler = pruefen.buch_pruefen(lesen.buch_lesen(buch))
    assert any("Kopf" in f.text for f in fehler)


def test_sammeln_zaehlt_gehalten_gebrochen_offen(buch: Path):
    _schreib(buch, "test-2025-002", person=PERSON_KOPF, ausgang="1",
             beleg="https://example.org/b", am="2025-11-02")
    _schreib(buch, "test-2025-003", person=PERSON_KOPF, ausgang="0",
             beleg="https://example.org/b", am="2025-11-02")
    _schreib(buch, "test-2025-004", person=PERSON_KOPF.replace("Oberbürgermeisterin", "Bürgermeisterin"))
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG, encoding="utf-8")
    b = lesen.buch_lesen(buch)
    assert pruefen.buch_pruefen(b) == []
    liste = personen.sammeln(bewerten.buch_bewerten(b)["wetten"])
    assert len(liste) == 1
    p = liste[0]
    assert (p["name"], p["zusagen"], p["gehalten"], p["gebrochen"], p["offen"], p["sonstige"]) == \
        ("Erika Muster", 4, 1, 1, 2, 0)
    assert p["aemter"] == ["Bürgermeisterin", "Oberbürgermeisterin"]
    assert p["slug"] == "erika-muster"


def test_sammeln_sortiert_nach_aufgeloesten(buch: Path):
    _schreib(buch, "test-2025-002", person=PERSON_KOPF.replace("Erika Muster", "Anna Zett"),
             ausgang="1", beleg="https://example.org/b", am="2025-11-02")
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG, encoding="utf-8")
    liste = personen.sammeln(bewerten.buch_bewerten(lesen.buch_lesen(buch))["wetten"])
    assert [p["name"] for p in liste] == ["Anna Zett", "Erika Muster"]


def test_seiten_schreiben_baut_personenseite_und_verweise(buch: Path, tmp_path: Path):
    _schreib(buch, "test-2025-002", person=PERSON_KOPF, ausgang="1",
             beleg="https://example.org/b", am="2025-11-02")
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    pfade = seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="x")
    namen = {p.relative_to(aus).as_posix() for p in pfade}
    assert "person/erika-muster.html" in namen
    seite = (aus / "person" / "erika-muster.html").read_text(encoding="utf-8")
    assert "Erika Muster" in seite and "Oberbürgermeisterin" in seite
    assert "kein Urteil über die Person" in seite
    assert "wette/test-2025-002.html" in seite
    assert "test-2025-001" not in seite
    index = (aus / "index.html").read_text(encoding="utf-8")
    assert 'href="person/erika-muster.html"' in index
    wette = (aus / "wette" / "test-2025-002.html").read_text(encoding="utf-8")
    assert 'href="../person/erika-muster.html"' in wette


def test_ohne_personen_keine_personenseiten_und_kein_abschnitt(buch: Path, tmp_path: Path):
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    pfade = seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="x")
    assert not any("person/" in p.relative_to(aus).as_posix() for p in pfade)
    assert "person/" not in (aus / "index.html").read_text(encoding="utf-8")


def test_englisches_buch_hat_englische_personenseite(buch: Path, tmp_path: Path):
    meta = (buch / "BUCH.md").read_text(encoding="utf-8").replace("format: v1", "format: v1\nsprache: en")
    (buch / "BUCH.md").write_text(meta, encoding="utf-8")
    _schreib(buch, "test-2025-002", person="person:\n  name: Jo Doe\n  amt: Mayor")
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="x")
    seite = (aus / "person" / "jo-doe.html").read_text(encoding="utf-8")
    assert "no judgement of the person" in seite


def test_json_enthaelt_personen(buch: Path, tmp_path: Path):
    import json
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG, encoding="utf-8")
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="x")
    daten = json.loads((aus / "wettbuch.json").read_text(encoding="utf-8"))
    assert daten["personen"][0]["name"] == "Erika Muster"
    assert daten["personen"][0]["wetten"] == ["test-2025-001"]


# GU-BM (Felix 750, 20.11.2026): frühere Amtsinhaber nicht wie amtierende zeigen.
ZUORDNUNG_BIS = ZUORDNUNG.replace(
    "    zugeordnet_am: 2026-11-16\n",
    "    zugeordnet_am: 2026-11-16\n    amt_bis: 2025-10-31\n"
    "    amt_bis_beleg: https://example.org/amtszeit\n")


def test_amt_bis_wird_aus_personen_datei_gelesen_und_geprueft(buch: Path):
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG_BIS, encoding="utf-8")
    b = lesen.buch_lesen(buch)
    assert pruefen.buch_pruefen(b) == []
    p = personen.person_von(b["wetten"][0])
    assert str(p["amt_bis"]) == "2025-10-31"
    assert p["amt_bis_beleg"] == "https://example.org/amtszeit"


def test_amt_bis_ohne_beleg_ist_fehler(buch: Path):
    ohne = ZUORDNUNG_BIS.replace("    amt_bis_beleg: https://example.org/amtszeit\n", "")
    (buch / "PERSONEN.yaml").write_text(ohne, encoding="utf-8")
    fehler = pruefen.buch_pruefen(lesen.buch_lesen(buch))
    assert any(f.feld.endswith("amt_bis_beleg") for f in fehler)


def test_amt_bis_kein_datum_ist_fehler(buch: Path):
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG_BIS.replace("2025-10-31", "Herbst 2025"), encoding="utf-8")
    fehler = pruefen.buch_pruefen(lesen.buch_lesen(buch))
    assert any(f.feld.endswith("amt_bis") for f in fehler)


def test_amt_bis_im_kopf_wird_geprueft(buch: Path):
    _schreib(buch, "test-2025-002", person=PERSON_KOPF + "\n  amt_bis: 2025-10-31")
    fehler = pruefen.buch_pruefen(lesen.buch_lesen(buch))
    assert any(f.feld == "person.amt_bis_beleg" for f in fehler)


def test_personenseite_zeigt_bis_datum_mit_beleg(buch: Path, tmp_path: Path):
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG_BIS, encoding="utf-8")
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="x")
    seite = (aus / "person" / "erika-muster.html").read_text(encoding="utf-8")
    assert "Oberbürgermeisterin (bis 31.10.2025)" in seite
    assert 'href="https://example.org/amtszeit"' in seite
    wette = (aus / "wette" / "test-2025-001.html").read_text(encoding="utf-8")
    assert "(Oberbürgermeisterin, bis 31.10.2025)" in wette
    index = (aus / "index.html").read_text(encoding="utf-8")
    assert "Oberbürgermeisterin (bis 31.10.2025)" in index
    import json
    daten = json.loads((aus / "wettbuch.json").read_text(encoding="utf-8"))
    assert daten["personen"][0]["aemter"] == ["Oberbürgermeisterin"]
    assert daten["personen"][0]["amt_bis"] == {
        "Oberbürgermeisterin": {"bis": "2025-10-31", "beleg": "https://example.org/amtszeit"}}


def test_ohne_amt_bis_bleibt_anzeige_wie_bisher(buch: Path, tmp_path: Path):
    (buch / "PERSONEN.yaml").write_text(ZUORDNUNG, encoding="utf-8")
    b = lesen.buch_lesen(buch)
    aus = tmp_path / "site"
    seiten.seiten_schreiben(b["meta"], bewerten.buch_bewerten(b), aus, build_zeit="x")
    seite = (aus / "person" / "erika-muster.html").read_text(encoding="utf-8")
    assert "(bis " not in seite
