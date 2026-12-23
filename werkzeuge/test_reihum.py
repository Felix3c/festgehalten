"""Tests ohne Netz für reihum.py (pytest werkzeuge/test_reihum.py)."""
import os
from datetime import date, datetime
from pathlib import Path

from reihum import (bericht, buecher_finden, letzter_gang, main, offene_wetten, sperrliste,
                    uebersicht, warteliste)

HEUTE = date(2026, 11, 8)


def _alt(pfad: Path, tag: date) -> None:
    t = datetime(tag.year, tag.month, tag.day, 12).timestamp()
    os.utime(pfad, (t, t))


def _ordner(tmp_path: Path, name: str, kinder: list[str], mtime: date = date(2026, 1, 1)) -> Path:
    d = tmp_path / f"{name}-belege"
    d.mkdir()
    for kind in kinder:
        (d / kind).mkdir()
        _alt(d / kind, mtime)
    return d


def test_neuestes_datum_aus_ordnernamen(tmp_path):
    d = _ordner(tmp_path, "riga", ["scan-2026-11-01", "live-2026-11-06", "werkzeug"])
    assert letzter_gang(d) == date(2026, 11, 6)


def test_aenderungszeit_zaehlt_auch_ohne_datum_im_namen(tmp_path):
    d = _ordner(tmp_path, "ljubljana", ["wayback-2026-10-19"])
    (d / "r1108").mkdir()
    _alt(d / "r1108", date(2026, 11, 8))
    assert letzter_gang(d) == date(2026, 11, 8)


def test_ordner_ohne_alles_gilt_als_nie(tmp_path):
    d = tmp_path / "x-belege"
    d.mkdir()
    assert letzter_gang(d) is None


def test_sperrliste_lesen_ueberspringt_kommentare(tmp_path):
    f = tmp_path / "REIHUM-GESPERRT.txt"
    f.write_text("# Kommentar\nstuttgart | 08.11.2026 | robots sperrt ClaudeBot\n\nwuppertal|08.11.2026|403\n",
                 encoding="utf-8")
    assert sperrliste(f) == {"stuttgart": "robots sperrt ClaudeBot", "wuppertal": "403"}
    assert sperrliste(tmp_path / "fehlt.txt") == {}


def test_uebersicht_sortiert_aelteste_zuerst_gesperrte_ans_ende(tmp_path):
    _ordner(tmp_path, "aachen", ["live-2026-11-08"])
    _ordner(tmp_path, "essen", ["scan-2026-10-31"])
    (tmp_path / "neu-belege").mkdir()
    _ordner(tmp_path, "stuttgart", ["scan-2026-10-25"])
    zeilen = uebersicht(tmp_path, HEUTE, {"stuttgart": "robots"})
    assert [z["buch"] for z in zeilen] == ["neu", "essen", "aachen", "stuttgart"]
    assert zeilen[1]["tage"] == 8
    assert zeilen[0]["tage"] is None
    assert zeilen[3]["sperre"] == "robots"


def test_heute_schon_gelaufen_wird_markiert(tmp_path):
    _ordner(tmp_path, "aachen", ["live-2026-11-08"])
    text = bericht(uebersicht(tmp_path, HEUTE, {}))
    assert "aachen" in text and "HEUTE SCHON" in text


def test_ordner_ohne_buch_ist_nur_kandidat_und_kommt_nach_den_buechern(tmp_path):
    _ordner(tmp_path, "aachen", ["live-2026-11-08"])
    _ordner(tmp_path, "lissabon", ["roh-2026-10-19"])
    zeilen = uebersicht(tmp_path, HEUTE, {}, buecher={"aachen"})
    assert [(z["buch"], z["kandidat"]) for z in zeilen] == [("aachen", False), ("lissabon", True)]
    assert "NUR KANDIDAT" in bericht(zeilen)


def test_buecher_finden_hauptzweig_worktree_und_alias(tmp_path):
    (tmp_path / "wettbuch" / "buecher" / "koeln").mkdir(parents=True)
    (tmp_path / "wettbuch-riga").mkdir()
    (tmp_path / "wettbuch-neapel").mkdir()
    gefunden = buecher_finden(tmp_path)
    assert {"koeln", "riga", "neapel", "napoli"} <= gefunden


def test_warteliste_lesen_mit_datum(tmp_path):
    f = tmp_path / "REIHUM-WARTEN.txt"
    f.write_text("# buch | ab JJJJ-MM-TT | Grund\nwien | 2026-11-13 | Liste bis 06.11. gelesen\n"
                 "kaputt | morgen | ohne Datum\n", encoding="utf-8")
    assert warteliste(f) == {"wien": (date(2026, 11, 13), "Liste bis 06.11. gelesen")}
    assert warteliste(tmp_path / "fehlt.txt") == {}


def test_wartendes_buch_rutscht_vor_den_gesperrten_ans_ende(tmp_path):
    _ordner(tmp_path, "wien", ["scan-2026-11-01"])
    _ordner(tmp_path, "essen", ["scan-2026-11-06"])
    _ordner(tmp_path, "stuttgart", ["scan-2026-10-25"])
    warten = {"wien": (date(2026, 11, 13), "Liste gelesen")}
    zeilen = uebersicht(tmp_path, HEUTE, {"stuttgart": "robots"}, warten=warten)
    assert [z["buch"] for z in zeilen] == ["essen", "wien", "stuttgart"]
    assert "WARTET BIS 13.11." in bericht(zeilen)


def test_warten_endet_am_stichtag(tmp_path):
    _ordner(tmp_path, "wien", ["scan-2026-11-01"])
    _ordner(tmp_path, "essen", ["scan-2026-11-06"])
    warten = {"wien": (date(2026, 11, 13), "Liste gelesen")}
    zeilen = uebersicht(tmp_path, date(2026, 11, 13), {}, warten=warten)
    assert [z["buch"] for z in zeilen] == ["wien", "essen"]
    assert "WARTET" not in bericht(zeilen)


def _alt_um(pfad: Path, zeitpunkt: datetime) -> None:
    t = zeitpunkt.timestamp()
    os.utime(pfad, (t, t))


def test_gleicher_tag_frueher_besuch_kommt_zuerst(tmp_path):
    # Anlass 13.11.2026 ~01:45: alle Bücher „1 Tag“, Antwerpen stand oben, war aber erst 2 h her.
    spaet = _ordner(tmp_path, "antwerpen", ["scan-2026-11-12"])
    _alt_um(spaet / "scan-2026-11-12", datetime(2026, 11, 12, 23, 55))
    frueh = _ordner(tmp_path, "luxemburg", ["scan-2026-11-12"])
    _alt_um(frueh / "scan-2026-11-12", datetime(2026, 11, 12, 21, 16))
    zeilen = uebersicht(tmp_path, date(2026, 11, 13), {}, jetzt=datetime(2026, 11, 13, 1, 45))
    assert [z["buch"] for z in zeilen] == ["luxemburg", "antwerpen"]


def test_besuch_unter_zwoelf_stunden_wird_markiert(tmp_path):
    d = _ordner(tmp_path, "antwerpen", ["scan-2026-11-12"])
    _alt_um(d / "scan-2026-11-12", datetime(2026, 11, 12, 23, 55))
    zeilen = uebersicht(tmp_path, date(2026, 11, 13), {}, jetzt=datetime(2026, 11, 13, 1, 45))
    assert zeilen[0]["stunden"] == 1
    assert "VOR 1 STD." in bericht(zeilen)


def test_besuch_ueber_zwoelf_stunden_ohne_marke(tmp_path):
    d = _ordner(tmp_path, "riga", ["scan-2026-11-12"])
    _alt_um(d / "scan-2026-11-12", datetime(2026, 11, 12, 9, 0))
    zeilen = uebersicht(tmp_path, date(2026, 11, 13), {}, jetzt=datetime(2026, 11, 13, 1, 45))
    assert "STD." not in bericht(zeilen)


# GU-FT3 (22.11.2026): bremen-003, ki-005 und bund-015 wurden beim Reihum gelesen und übersehen,
# weil niemand die offenen Wetten des Buchs vor Augen hatte.
def _wette(home: Path, repo: str, buch: str, nr: int, am: str, mehr: str = "") -> None:
    d = home / repo / "buecher" / buch
    (d / "wetten").mkdir(parents=True, exist_ok=True)
    (d / "BUCH.md").write_text("---\ntitel: Buch\n---\n", encoding="utf-8")
    (d / "wetten" / f"{nr}.md").write_text(
        f'---\nid: {buch}-{nr}\nfrage: "Öffnet Platz {nr}?"\npruefung_am: {am}\n{mehr}---\n', encoding="utf-8")


def test_offene_wetten_auch_noch_nicht_faellige_nach_prueftag(tmp_path):
    _wette(tmp_path, "wettbuch", "bremen", 1, "2027-01-01")
    _wette(tmp_path, "wettbuch", "bremen", 2, "2026-11-01")
    _wette(tmp_path, "wettbuch", "bremen", 3, "2026-10-01", "ausgang: 0\n")
    _wette(tmp_path, "wettbuch", "bremen", 4, "2026-10-01", "ersetzt_durch: bremen-1\n")
    assert [w["id"] for w in offene_wetten(tmp_path, "bremen")] == ["bremen-2", "bremen-1"]


def test_offene_wetten_master_geht_vor_altem_zweig(tmp_path):
    _wette(tmp_path, "wettbuch", "bologna", 1, "2026-11-14", "ausgang: 1\n")
    _wette(tmp_path, "wettbuch-bologna", "bologna", 1, "2026-11-14")
    assert offene_wetten(tmp_path, "bologna") == []


def test_offene_wetten_buch_nur_auf_zweig_und_alias(tmp_path):
    _wette(tmp_path, "wettbuch-leeds", "leeds", 1, "2026-12-01")
    _wette(tmp_path, "wettbuch", "neapel", 2, "2026-12-01")
    assert [w["id"] for w in offene_wetten(tmp_path, "leeds")] == ["leeds-1"]
    assert [w["id"] for w in offene_wetten(tmp_path, "napoli")] == ["neapel-2"]


def test_offen_liste_zeigt_frage_und_prueftag(tmp_path, monkeypatch, capsys):
    _wette(tmp_path, "wettbuch", "bremen", 1, "2027-01-01")
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    assert main(["--offen", "bremen"]) == 0
    aus = capsys.readouterr().out
    assert "bremen-1" in aus and "01.01.2027" in aus and "Öffnet Platz 1?" in aus


def test_offen_unbekanntes_buch_ist_fehler_statt_leer(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    assert main(["--offen", "bremne"]) == 2
    assert "bremne" in capsys.readouterr().err


def test_uebersicht_verweist_auf_offene_wetten(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    assert main([str(tmp_path)]) == 0
    aus = capsys.readouterr().out
    assert "--offen" in aus
    assert "geänderte Zeile" in aus  # luxemburg-002: Datum still geändert, nur Links verglichen
