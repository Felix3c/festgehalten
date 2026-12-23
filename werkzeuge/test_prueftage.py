"""Tests ohne Netz für prueftage.py (pytest werkzeuge/test_prueftage.py)."""
from datetime import date
from pathlib import Path

import pytest

from prueftage import bericht, faellige, main

HEUTE = date(2026, 11, 6)


def _w(id_="x-1", pruefung=date(2026, 11, 1), ausgang=None):
    return {"id": id_, "frage": "Kommt es?", "pruefung_am": pruefung, "ausgang": ausgang,
            "institution": "Stadt X", "prognosen": []}


def test_offene_wette_mit_prueftag_heute_oder_frueher_wird_gemeldet():
    funde = [("a", _w("x-1", date(2026, 11, 6))), ("a", _w("x-2", date(2026, 11, 7)))]
    erg = faellige(funde, HEUTE)
    assert [z["id"] for z in erg] == ["x-1"]


def test_aufgeloeste_wette_wird_nicht_gemeldet():
    erg = faellige([("a", _w("x-1", ausgang="ja"))], HEUTE)
    assert erg == []


def test_ersetzte_wette_wird_nicht_gemeldet():
    # FORMAT.md §1.3.3: ein ersetzter Eintrag bleibt stehen, wird aber nie aufgelöst
    w = _w("x-1")
    w["ersetzt_durch"] = "x-9"
    assert faellige([("a", w)], HEUTE) == []


def test_gleiche_wette_auf_zwei_zweigen_einmal_mit_beiden_quellen():
    erg = faellige([("buch-a", _w("x-1")), ("probe", _w("x-1"))], HEUTE)
    assert len(erg) == 1
    assert erg[0]["quellen"] == ["buch-a", "probe"]


def test_ist_eine_kopie_aufgeloest_gilt_die_wette_als_erledigt():
    erg = faellige([("alt", _w("x-1")), ("master", _w("x-1", ausgang="nein"))], HEUTE)
    assert erg == []


def test_sortiert_nach_prueftag_dann_id():
    funde = [("a", _w("b-1", date(2026, 11, 2))), ("a", _w("a-1", date(2026, 11, 2))),
             ("a", _w("c-1", date(2026, 10, 1)))]
    assert [z["id"] for z in faellige(funde, HEUTE)] == ["c-1", "a-1", "b-1"]


def test_prueftag_als_text_wird_verstanden():
    erg = faellige([("a", _w("x-1", "2026-11-01"))], HEUTE)
    assert erg[0]["pruefung_am"] == date(2026, 11, 1)


def test_wette_ohne_prueftag_wird_uebersprungen():
    w = _w()
    del w["pruefung_am"]
    assert faellige([("a", w)], HEUTE) == []


def test_bericht_ohne_treffer():
    assert "Keine offene Wette" in bericht([], HEUTE)


def test_bericht_nennt_tage_ueber_und_quelle():
    text = bericht(faellige([("buch-leeds", _w("leeds-1", date(2026, 11, 1)))], HEUTE), HEUTE)
    assert "leeds-1" in text and "5 Tage über" in text and "buch-leeds" in text


def _buch(wurzel: Path, stadt: str, id_: str, pruefung: str, ausgang: str = "null") -> Path:
    buecher = wurzel / "buecher"
    (buecher / stadt / "wetten").mkdir(parents=True)
    (buecher / stadt / "BUCH.md").write_text(
        f"---\ninstitution: Stadt {stadt}\ntitel: {stadt}\n---\nText\n", encoding="utf-8")
    (buecher / stadt / "wetten" / f"{id_}.md").write_text(
        f"---\nid: {id_}\ninstitution: Stadt {stadt}\nfrage: \"Kommt es?\"\ntyp: ja_nein\n"
        f"pruefung_am: {pruefung}\nprognosen: []\nausgang: {ausgang}\n---\n", encoding="utf-8")
    return buecher


def test_main_liest_mehrere_buecher_ordner_und_meldet_exit_1(tmp_path, capsys):
    a = _buch(tmp_path / "master", "bonn", "bonn-1", "2026-12-01")
    b = _buch(tmp_path / "wettbuch-leeds", "leeds", "leeds-1", "2026-11-01")
    code = main([str(a), str(b), "--heute", "2026-11-06"])
    aus = capsys.readouterr().out
    assert code == 1
    assert "leeds-1" in aus and "bonn-1" not in aus and "wettbuch-leeds" in aus


def test_main_ohne_treffer_exit_0(tmp_path, capsys):
    a = _buch(tmp_path / "master", "bonn", "bonn-1", "2026-12-01")
    assert main([str(a), "--heute", "2026-11-06"]) == 0


def test_bericht_markiert_wette_die_nur_auf_einem_zweig_liegt():
    erg = faellige([("wettbuch-leeds", _w("leeds-1")), ("wettbuch", _w("bonn-1"))], HEUTE)
    text = bericht(erg, HEUTE, haupt="wettbuch")
    zeilen = {z.split("]")[0]: z for z in text.splitlines() if z.startswith("- ")}
    assert any("leeds-1" in z and "NUR ZWEIG" in z for z in zeilen.values())
    assert any("bonn-1" in z and "NUR ZWEIG" not in z for z in zeilen.values())


def test_nur_eigene_liest_im_worktree_nur_das_buch_mit_seinem_namen(tmp_path, capsys):
    haupt = _buch(tmp_path / "wettbuch", "bonn", "bonn-1", "2026-12-01")
    zweig = _buch(tmp_path / "wettbuch-leeds", "leeds", "leeds-1", "2026-11-01")
    alt = zweig / "bonn" / "wetten"
    (zweig / "bonn" / "wetten").mkdir(parents=True)
    (zweig / "bonn" / "BUCH.md").write_text("---\ntitel: bonn\n---\n", encoding="utf-8")
    (alt / "bonn-9.md").write_text(
        "---\nid: bonn-9\nfrage: alt\npruefung_am: 2026-01-01\nausgang: null\n---\n", encoding="utf-8")
    main([str(haupt), str(zweig), "--heute", "2026-11-06", "--nur-eigene"])
    aus = capsys.readouterr().out
    assert "leeds-1" in aus and "bonn-9" not in aus


# --- Seite „Diese Woche wird geprüft“ (Frage 709, 20.11.2026) ---

from prueftage import woche, woche_html  # noqa: E402


def _wb(id_, pruefung, buch="bonn", ausgang=None):
    w = _w(id_, pruefung, ausgang)
    w["_buch"] = buch
    return w


def test_woche_nimmt_heute_bis_sechs_tage_danach():
    funde = [("wettbuch", _wb("b-0", date(2026, 11, 5))), ("wettbuch", _wb("b-1", date(2026, 11, 6))),
             ("wettbuch", _wb("b-7", date(2026, 11, 12))), ("wettbuch", _wb("b-8", date(2026, 11, 13)))]
    assert [z["id"] for z in woche(funde, HEUTE)] == ["b-1", "b-7"]


def test_woche_zeigt_nur_wetten_aus_master():
    # Bücher ohne Erlaubnis (Leeds u. a.) liegen nur auf Zweigen: ihr Text darf nicht auf die Seite
    funde = [("wettbuch-leeds", _wb("leeds-1", date(2026, 11, 7), "leeds")),
             ("wettbuch", _wb("bonn-1", date(2026, 11, 7)))]
    assert [z["id"] for z in woche(funde, HEUTE)] == ["bonn-1"]


def test_woche_laesst_aufgeloeste_und_ersetzte_weg():
    ersetzt = _wb("b-2", date(2026, 11, 7))
    ersetzt["ersetzt_durch"] = "b-9"
    funde = [("wettbuch", _wb("b-1", date(2026, 11, 7), ausgang="ja")), ("wettbuch", ersetzt)]
    assert woche(funde, HEUTE) == []


def test_woche_html_verlinkt_wette_und_maskiert_text():
    w = _wb("bonn-1", date(2026, 11, 8))
    w["frage"] = "Kommt <b>es</b> & wann?"
    text = woche_html(woche([("wettbuch", w)], HEUTE), HEUTE)
    assert 'href="bonn/wette/bonn-1.html"' in text
    assert "Kommt &lt;b&gt;es&lt;/b&gt; &amp; wann?" in text
    assert "So 08.11.2026" in text and "Diese Woche wird geprüft" in text


def test_woche_html_leer_sagt_das():
    assert "keine Wette" in woche_html([], HEUTE)


def test_main_schreibt_wochenseite(tmp_path):
    haupt = _buch(tmp_path / "wettbuch", "bonn", "bonn-1", "2026-11-09")
    ziel = tmp_path / "out" / "diese-woche.html"
    main([str(haupt), "--heute", "2026-11-06", "--woche-html", str(ziel)])
    assert 'href="bonn/wette/bonn-1.html"' in ziel.read_text(encoding="utf-8")


def test_woche_laesst_zurueckgezogene_weg():
    w = _wb("b-1", date(2026, 11, 7))
    w["zurueckgezogen"] = {"am": date(2026, 11, 5), "grund": "Fehler"}
    assert woche([("wettbuch", w)], HEUTE) == []


def test_nur_seite_geht_in_anders_benannter_kopie_und_endet_mit_null(tmp_path):
    # GitHub checkt nach festgehalten/ aus, nicht nach wettbuch/; ein faelliger Prueftag darf den Bau nicht abbrechen
    buecher = _buch(tmp_path / "festgehalten", "bonn", "bonn-1", "2026-11-06")
    site = tmp_path / "site"
    site.mkdir()
    (site / "index.html").write_text("<h1>festgehalten</h1><p>Text</p>", encoding="utf-8")
    ziel = site / "diese-woche.html"
    aufruf = [str(buecher), "--heute", "2026-11-06", "--woche-html", str(ziel), "--nur-seite"]
    assert main(aufruf) == 0
    assert 'href="bonn/wette/bonn-1.html"' in ziel.read_text(encoding="utf-8")
    assert main(aufruf) == 0
    assert (site / "index.html").read_text(encoding="utf-8").count('href="diese-woche.html"') == 1


def test_nur_seite_lehnt_mehrere_ordner_ab(tmp_path):
    # sonst gälte ein Zweig (Bücher ohne Erlaubnis) als master
    a = _buch(tmp_path / "wettbuch", "bonn", "bonn-1", "2026-11-07")
    b = _buch(tmp_path / "wettbuch-leeds", "leeds", "leeds-1", "2026-11-07")
    with pytest.raises(SystemExit):
        main([str(a), str(b), "--woche-html", str(tmp_path / "w.html"), "--nur-seite"])


def test_wochenseite_sagt_dass_sie_nur_beim_hochladen_neu_entsteht():
    assert "beim Hochladen" in woche_html([], HEUTE)


# G-WL (Frage 812, Felix 27.11.2026): nie angesehene Wetten nach oben


def _mit_vermerk(w, am):
    w = dict(w)
    w["vermerke"] = [{"am": am, "text": "gesucht"}]
    return w


def test_vermerk_am_oder_nach_prueftag_zaehlt_als_angesehen():
    erg = faellige([("a", _mit_vermerk(_w("x-1"), date(2026, 11, 1)))], HEUTE)
    assert erg[0]["angesehen"] is True


def test_vermerk_vor_dem_prueftag_zaehlt_nicht():
    erg = faellige([("a", _mit_vermerk(_w("x-1"), date(2026, 10, 15)))], HEUTE)
    assert erg[0]["angesehen"] is False


def test_ohne_vermerke_nie_angesehen():
    assert faellige([("a", _w("x-1"))], HEUTE)[0]["angesehen"] is False


def test_vermerk_auf_einem_zweig_reicht():
    erg = faellige([("buch-a", _w("x-1")),
                    ("wettbuch", _mit_vermerk(_w("x-1"), date(2026, 11, 3)))], HEUTE)
    assert erg[0]["angesehen"] is True


def test_nie_angesehene_stehen_oben_auch_bei_spaeterem_prueftag():
    alt = _mit_vermerk(_w("x-1", date(2026, 10, 1)), date(2026, 10, 2))
    neu = _w("x-2", date(2026, 11, 5))
    erg = faellige([("a", alt), ("a", neu)], HEUTE)
    assert [z["id"] for z in erg] == ["x-2", "x-1"]


def test_bericht_zeigt_spalte_und_zahl_der_nie_angesehenen():
    alt = _mit_vermerk(_w("x-1", date(2026, 10, 1)), date(2026, 10, 2))
    erg = faellige([("wettbuch", alt), ("wettbuch", _w("x-2"))], HEUTE)
    text = bericht(erg, HEUTE)
    assert "1 davon seit dem Prüftag nie angesehen" in text
    zeilen = [z for z in text.splitlines() if z.startswith("- ")]
    assert "angesehen: nein" in zeilen[0] and "x-2" in zeilen[0]
    assert "angesehen: ja" in zeilen[1] and "x-1" in zeilen[1]


def test_vermerk_mit_textdatum_wird_gelesen():
    erg = faellige([("a", _mit_vermerk(_w("x-1"), "2026-11-02"))], HEUTE)
    assert erg[0]["angesehen"] is True
