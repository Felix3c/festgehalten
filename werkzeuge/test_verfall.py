"""Tests ohne Netz für verfall.py (pytest werkzeuge/test_verfall.py)."""
from datetime import date

from verfall import ablauf, bericht, faellig, main

HEUTE = date(2026, 11, 2)


def _w(id_="x-1", **extra):
    w = {"id": id_, "institution": "Stadt X", "frage": "Kommt es?", "ausgang": None,
         "pruefung_am": date(2025, 1, 1), "prognosen": []}
    w.update(extra)
    return w


def test_ablauf_nimmt_verfall_am_wenn_es_in_der_datei_steht():
    assert ablauf(_w(verfall_am=date(2028, 3, 1))) == date(2028, 3, 1)


def test_ablauf_standard_ist_pruefung_plus_zwei_jahre():
    assert ablauf(_w()) == date(2027, 1, 1)


def test_ablauf_versteht_datum_als_text():
    assert ablauf(_w(pruefung_am="2025-01-01")) == date(2027, 1, 1)
    assert ablauf(_w(verfall_am="2027-06-30")) == date(2027, 6, 30)


def test_ablauf_vom_schalttag_faellt_auf_den_28_februar():
    assert ablauf(_w(pruefung_am=date(2024, 2, 29))) == date(2026, 2, 28)


def test_ablauf_ohne_jedes_datum_ist_none():
    w = _w()
    del w["pruefung_am"]
    assert ablauf(w) is None


def test_genau_60_tage_voraus_wird_gemeldet_61_nicht():
    ja = _w("ja", verfall_am=date(2027, 1, 1))  # 60 Tage nach dem 02.11.2026
    nein = _w("nein", verfall_am=date(2027, 1, 2))
    assert [z["id"] for z in faellig([ja, nein], HEUTE)["bald"]] == ["ja"]


def test_schon_abgelaufene_wette_steht_getrennt():
    w = _w(verfall_am=date(2026, 11, 1))
    erg = faellig([w], HEUTE)
    assert [z["id"] for z in erg["abgelaufen"]] == ["x-1"]
    assert erg["bald"] == []


def test_am_stichtag_selbst_ist_sie_noch_nicht_abgelaufen():
    # FORMAT.md §2.3: erst NACH verfall_am gilt sie als verfallen.
    erg = faellig([_w(verfall_am=HEUTE)], HEUTE)
    assert erg["abgelaufen"] == []
    assert erg["bald"][0]["tage"] == 0


def test_nur_offene_wetten_zaehlen():
    gleich = {"verfall_am": date(2026, 12, 1)}
    wetten = [
        _w("aufgeloest", ausgang=1, typ="ja_nein", prognosen=[], **gleich),
        _w("null", ausgang=0, typ="ja_nein", prognosen=[], **gleich),
        _w("verfallen", ausgang="verfallen", prognosen=[], **gleich),
        _w("strittig", ausgang="strittig", prognosen=[], **gleich),
        _w("ersetzt", ersetzt_durch="x-2", prognosen=[], **gleich),
    ]
    assert faellig(wetten, HEUTE) == {"bald": [], "abgelaufen": [], "ohne_datum": []}


def test_wette_ohne_datum_wird_gemeldet_nicht_verschluckt():
    w = _w("kaputt")
    del w["pruefung_am"]
    assert [z["id"] for z in faellig([w], HEUTE)["ohne_datum"]] == ["kaputt"]


def test_sortiert_nach_frist_zuerst():
    a = _w("spaet", verfall_am=date(2026, 12, 20))
    b = _w("frueh", verfall_am=date(2026, 11, 10))
    assert [z["id"] for z in faellig([a, b], HEUTE)["bald"]] == ["frueh", "spaet"]


def test_tage_grenze_ist_einstellbar():
    w = _w(verfall_am=date(2026, 11, 20))
    assert faellig([w], HEUTE, tage=10)["bald"] == []
    assert len(faellig([w], HEUTE, tage=18)["bald"]) == 1


def test_bericht_nennt_frist_und_kennung():
    text = bericht(faellig([_w("bonn-1", verfall_am=date(2026, 12, 1))], HEUTE), HEUTE, 60)
    assert "bonn-1" in text and "01.12.2026" in text and "29 Tage" in text


def test_bericht_sagt_klar_wenn_nichts_ansteht():
    assert "Keine" in bericht(faellig([], HEUTE), HEUTE, 60)


def test_main_liest_buchordner_und_gibt_exit_1_bei_abgelaufenen(tmp_path, capsys):
    buch = tmp_path / "x"
    buch.mkdir()
    (buch / "BUCH.md").write_text("---\ntitel: X\n---\n", encoding="utf-8")
    (buch / "x-1.md").write_text(
        "---\nid: x-1\ninstitution: Stadt X\nfrage: F\nausgang:\nprognosen: []\n"
        "verfall_am: 2020-01-01\n---\n", encoding="utf-8")
    assert main([str(tmp_path), "--heute", "2026-11-02"]) == 1
    assert "x-1" in capsys.readouterr().out
