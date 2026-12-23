"""Tests für die Archivsicherung (ohne Netz)."""
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import archivsicherung as a  # noqa: E402
import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _cdx_leeren():
    a._CDX.clear()


def test_zitat_mit_typografie_und_tags_wird_gefunden():
    html = "<p>Der Erweiterungsneubau soll <b>voraussichtlich</b> im Sommer 2027 fertig&nbsp;sein.</p>"
    assert a.zitat_in_text("„Der Erweiterungsneubau soll voraussichtlich im Sommer 2027 fertig sein.“", html) == []


def test_fehlender_teil_wird_gemeldet():
    fehlt = a.zitat_in_text("Die Bibliothek eröffnet 2026 […] mit neuem Café im Erdgeschoss", "Die Bibliothek eröffnet 2026.")
    assert fehlt == ["mit neuem café im erdgeschoss"]


def test_auslassung_teilt_zitat_und_kurze_reste_fallen_weg():
    assert a.zitat_teile("Anfang 2027: Start der Taktverdichtung … auf 903 …") == ["anfang 2027 start der taktverdichtung"]


def test_entities_und_abkuerzungs_tags_werden_aufgeloest():
    html = ('September 2025 sollen die <abbr title="K&ouml;lner Verkehrs-Betriebe">KVB</abbr>-Linien 13 '
            'und 18 auf der Br&uuml;cke wieder in Betrieb genommen werden.')
    assert a.zitat_in_text("September 2025 sollen die KVB-Linien 13 und 18 auf der Brücke wieder in "
                           "Betrieb genommen werden.", html) == []


def test_weiches_trennzeichen_trennt_kein_wort():
    assert a.norm_text("Entsorgungs&shy;wirtschaft und Stadt­kasse") == "entsorgungswirtschaft und stadtkasse"


def test_zerlegte_umlaute_gelten_als_wortgleich():
    # aachen.de schreibt „für“ als u + U+0308 (NFD); ohne NFC wird daraus „fu r“.
    assert a.zitat_in_text("bis Ende 2028 für die Menschen umgestaltet", "bis Ende 2028 für die Menschen umgestaltet.") == []


def test_umlaute_und_prozent_bleiben():
    assert a.norm_text("Grundsteuer-B: 11,0 % über Plan – Köln") == "grundsteuer b 11 0 % über plan köln"


def test_roh_url_setzt_id_einmal():
    url = "https://web.archive.org/web/20260312155054/https://www.dvg-duisburg.de/x"
    assert a.roh_url(url) == "https://web.archive.org/web/20260312155054id_/https://www.dvg-duisburg.de/x"
    assert a.roh_url(a.roh_url(url)) == a.roh_url(url)


def test_wetten_sammeln_liest_kopf_und_ueberspringt_buch_und_docs(tmp_path):
    (tmp_path / "wetten").mkdir()
    (tmp_path / "docs").mkdir()
    (tmp_path / "BUCH.md").write_text("---\nid: buch\nquelle: x\n---\n", encoding="utf-8")
    (tmp_path / "docs" / "notiz.md").write_text("---\nid: notiz\nquelle: x\n---\n", encoding="utf-8")
    (tmp_path / "wetten" / "b.md").write_text(
        '---\nid: stadt-2026-002\nquelle: https://example.org/b\nzitat: "soll 2027"\n---\n\n## Kontext\n', encoding="utf-8")
    (tmp_path / "wetten" / "a.md").write_text(
        "---\nid: stadt-2026-001\nquelle: https://example.org/a\n---\n", encoding="utf-8")
    wetten = a.wetten_sammeln([tmp_path, tmp_path])
    assert [w["id"] for w in wetten] == ["stadt-2026-001", "stadt-2026-002"]
    assert wetten[1]["zitat"] == "soll 2027"


def test_tabelle_rundreise(tmp_path):
    pfad = tmp_path / "r" / "archiv.csv"
    a.tabelle_schreiben(pfad, {"x-1": {"id": "x-1", "quelle": "q", "status": "ok"}})
    assert a.tabelle_lesen(pfad)["x-1"]["status"] == "ok"
    assert a.tabelle_lesen(tmp_path / "fehlt.csv") == {}


class _Antwort:
    def __init__(self, status=200, text="", url="", json_=None):
        self.status_code, self.text, self.url = status, text, url
        self.headers = {"content-type": "text/html"}
        self.content = text.encode()
        self.encoding = "utf-8"
        self._json = json_

    def json(self):
        return self._json


class _Sitzung:
    """Antwortet nach URL; merkt sich, ob Save Page Now angestoßen wurde."""

    def __init__(self, cdx=None, seiten=None, speichern_ziel=None):
        self.cdx, self.seiten, self.speichern_ziel = cdx, seiten or {}, speichern_ziel
        self.gespeichert = False

    def get(self, url, params=None, timeout=None, allow_redirects=True):
        if "/cdx/" in url:
            return _Antwort(text="x" if self.cdx else "", json_=self.cdx)
        if "/save/" in url:
            self.gespeichert = True
            return _Antwort(url=self.speichern_ziel or "https://web.archive.org/save/fehler")
        return _Antwort(text=self.seiten.get(url, ""), status=200 if url in self.seiten else 404)


WETTE = {"id": "w-1", "quelle": "https://example.org/a", "zitat": "soll im Sommer 2027 fertig sein"}


def test_pruefen_vorhandene_kopie_mit_zitat_ist_ok():
    s = _Sitzung(cdx=[["timestamp", "original"], ["20260101000000", "https://example.org/a"]],
                 seiten={"https://web.archive.org/web/20260101000000id_/https://example.org/a": "Es soll im Sommer 2027 fertig sein."})
    z = a.pruefen(s, WETTE, speichern=True)
    assert (z["status"], s.gespeichert) == ("ok", False)
    assert z["archiv"] == "https://web.archive.org/web/20260101000000/https://example.org/a"


def test_pruefen_ohne_kopie_stoesst_an_und_prueft_neue(monkeypatch):
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    neu = "https://web.archive.org/web/20261004010101/https://example.org/a"
    s = _Sitzung(speichern_ziel=neu,
                 seiten={"https://web.archive.org/web/20261004010101id_/https://example.org/a": "soll im Sommer 2027 fertig sein"})
    z = a.pruefen(s, WETTE, speichern=True)
    assert (z["status"], z["archiv"], s.gespeichert) == ("ok", neu, True)


def test_pruefen_ohne_speichern_meldet_kein_archiv():
    assert a.pruefen(_Sitzung(), WETTE, speichern=False)["status"] == "kein_archiv"


def test_pruefen_archivquelle_ohne_zitat_wird_nicht_neu_gespeichert():
    quelle = "https://web.archive.org/web/20260312155054/https://www.dvg-duisburg.de/x"
    s = _Sitzung(seiten={a.roh_url(quelle): "ganz anderer Text auf der Seite"})
    z = a.pruefen(s, {"id": "d-7", "quelle": quelle, "zitat": WETTE["zitat"]}, speichern=True)
    assert (z["status"], s.gespeichert) == ("zitat_fehlt", False)


def test_kein_archiv_prueft_live_seite():
    s = _Sitzung(seiten={WETTE["quelle"]: "Das Haus soll im Sommer 2027 fertig sein."})
    z = a.pruefen(s, WETTE, speichern=False)
    assert (z["status"], z["zitat_live"]) == ("kein_archiv", "ja")


def test_live_seite_weg_meldet_status():
    assert a.pruefen(_Sitzung(), WETTE, speichern=False)["zitat_live"] == "404"


def test_speichern_scheitert_trotzdem_live_pruefen(monkeypatch):
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    s = _Sitzung(seiten={WETTE["quelle"]: "anderer Text"})
    z = a.pruefen(s, WETTE, speichern=True)
    assert (z["status"], z["zitat_live"], s.gespeichert) == ("speichern_fehlgeschlagen", "nein", True)


def test_utf8_ohne_charset_wird_richtig_gelesen():
    antwort = _Antwort(text="")
    antwort.content = "Neues Café: Konsolidierungsmaßnahmen".encode("utf-8")
    antwort.encoding = "ISO-8859-1"
    antwort.text = antwort.content.decode("latin-1")
    assert a.text_aus_antwort(antwort) == ("Neues Café: Konsolidierungsmaßnahmen", False)


def test_docx_wird_als_text_gelesen():
    import io, zipfile
    puffer = io.BytesIO()
    with zipfile.ZipFile(puffer, "w") as z:
        z.writestr("word/document.xml", '<w:document><w:body><w:p><w:r><w:t>we continue to expect</w:t></w:r>'
                   '<w:r><w:t xml:space="preserve"> double-digit growth &amp; more.</w:t></w:r></w:p>'
                   '<w:p><w:r><w:t>Next.</w:t></w:r></w:p></w:body></w:document>')
    antwort = _Antwort(text="")
    antwort.headers = {"content-type": "application/vnd.openxmlformats-officedocument.wordprocessingml.document"}
    antwort.content = puffer.getvalue()
    text, ist_pdf = a.text_aus_antwort(antwort)
    assert not ist_pdf
    assert a.zitat_in_text("we continue to expect double-digit growth & more.", text) == []
    assert "more. Next." in " ".join(text.split())


def test_offene_wetten_nur_live_waehlt_live_woertliche_ohne_tragende_kopie():
    wetten = [{"id": i} for i in ("a", "b", "c", "d")]
    tabelle = {"a": {"status": "kein_archiv", "zitat_live": "ja"},
               "b": {"status": "zitat_fehlt", "zitat_live": "nein"},
               "c": {"status": "ok", "zitat_live": ""},
               "d": {"status": "zitat_fehlt", "zitat_live": "ja"}}
    assert [w["id"] for w in a.offene_wetten(wetten, tabelle, nur_live=True)] == ["a", "d"]
    assert [w["id"] for w in a.offene_wetten(wetten, tabelle, nur_live=False)] == ["a", "b", "d"]


def test_offene_wetten_nur_neue_waehlt_ungepruefte_und_fehler():
    wetten = [{"id": i} for i in ("a", "b", "c", "d")]
    tabelle = {"a": {"status": "zitat_fehlt", "zitat_live": "ja"},
               "b": {"status": "fehler", "zitat_live": ""},
               "c": {"status": "ok", "zitat_live": ""}}
    assert [w["id"] for w in a.offene_wetten(wetten, tabelle, nur_live=False, nur_neue=True)] == ["b", "d"]


def test_fehler_ueberschreibt_vorhandenen_befund_nicht():
    alt = {"id": "x-1", "status": "zitat_fehlt", "fehlt": "wort"}
    neu = {"id": "x-1", "status": "fehler", "fehlt": "ValueError"}
    assert a.zusammenfuehren(alt, neu) == alt


def test_fehler_ohne_vorhandenen_befund_wird_eingetragen():
    neu = {"id": "x-1", "status": "fehler", "fehlt": "ValueError"}
    assert a.zusammenfuehren(None, neu) == neu
    assert a.zusammenfuehren({"id": "x-1", "status": "fehler"}, neu) == neu


def test_neuer_befund_ersetzt_alten():
    alt = {"id": "x-1", "status": "zitat_fehlt"}
    neu = {"id": "x-1", "status": "ok"}
    assert a.zusammenfuehren(alt, neu) == neu


def test_ohne_zeile_meldet_nur_wetten_ohne_tabellenzeile():
    wetten = [{"id": i} for i in ("a", "b", "c")]
    tabelle = {"a": {"status": "ok"}, "c": {"status": "fehler"}}
    assert a.ohne_zeile(wetten, tabelle) == ["b"]


def test_luecken_listet_ohne_netz_und_meldet_exit_1(tmp_path, monkeypatch, capsys):
    buch = tmp_path / "b"
    buch.mkdir()
    for i in ("x-1", "x-2"):
        (buch / f"{i}.md").write_text(f"---\nid: {i}\nquelle: https://q/{i}\n---\n", encoding="utf-8")
    tab = tmp_path / "t.csv"
    a.tabelle_schreiben(tab, {"x-1": {"id": "x-1", "status": "ok"}})
    monkeypatch.setattr(a.requests, "Session", lambda: pytest.fail("kein Netz bei --luecken"))
    assert a.main([str(buch), "--tabelle", str(tab), "--luecken"]) == 1
    assert "x-2" in capsys.readouterr().out
    a.tabelle_schreiben(tab, {i: {"id": i, "status": "ok"} for i in ("x-1", "x-2")})
    assert a.main([str(buch), "--tabelle", str(tab), "--luecken"]) == 0


# --- GU-WA 10.11.2026: Auswahl nach Prüftag/ids und Beleg-Meldungen sichern ---

def _wette_datei(ordner, wid, pruefung, ausgang="null"):
    (ordner / f"{wid}.md").write_text(
        f"---\nid: {wid}\nquelle: https://example.org/{wid}\nzitat: \"x\"\n"
        f"pruefung_am: {pruefung}\nausgang: {ausgang}\n---\n", encoding="utf-8")


def test_wetten_sammeln_liest_pruefung_und_ausgang(tmp_path):
    _wette_datei(tmp_path, "w-1", "2026-11-20")
    w = a.wetten_sammeln([tmp_path])[0]
    assert (w["pruefung_am"], w["offen"]) == ("2026-11-20", True)


def test_faellig_bis_nimmt_nur_offene_mit_pruefung_bis_stichtag(tmp_path):
    _wette_datei(tmp_path, "w-1", "2026-11-20")
    _wette_datei(tmp_path, "w-2", "2026-12-11")
    _wette_datei(tmp_path, "w-3", "2026-11-05", ausgang="ja")
    _wette_datei(tmp_path, "w-4", "2026-12-10")
    ids = [w["id"] for w in a.faellig_bis(a.wetten_sammeln([tmp_path]), "2026-12-10")]
    assert ids == ["w-1", "w-4"]


def test_nur_ids_waehlt_genau_die_genannten(tmp_path):
    for i in ("w-1", "w-2", "w-3"):
        _wette_datei(tmp_path, i, "2026-11-20")
    ids = [w["id"] for w in a.nur_ids(a.wetten_sammeln([tmp_path]), ["w-3", "w-1"])]
    assert ids == ["w-1", "w-3"]


def test_main_pruefung_bis_bearbeitet_nur_faellige(tmp_path, monkeypatch):
    _wette_datei(tmp_path, "w-1", "2026-11-20")
    _wette_datei(tmp_path, "w-2", "2027-01-20")
    gesehen = []
    monkeypatch.setattr(a, "pruefen", lambda s, w, sp: gesehen.append(w["id"]) or {
        "id": w["id"], "quelle": w["quelle"], "status": "kein_archiv"})
    tab = tmp_path / "t.csv"
    assert a.main([str(tmp_path), "--tabelle", str(tab), "--pruefung-bis", "2026-12-10"]) == 0
    assert gesehen == ["w-1"]


def _stempel(tage_her=0):
    """Wayback-Stempel (UTC) von jetzt bzw. vor so vielen Tagen."""
    return (datetime.now(timezone.utc) - timedelta(days=tage_her)).strftime("%Y%m%d%H%M%S")


def test_beleg_sichern_schreibt_zeile_mit_archiv(tmp_path, monkeypatch):
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    neu = f"https://web.archive.org/web/{_stempel()}/https://example.org/beleg"
    s = _Sitzung(speichern_ziel=neu)
    tab = tmp_path / "belege.csv"
    z = a.beleg_sichern(s, "hamm-2026-013", "https://example.org/beleg", tab)
    assert (z["status"], z["archiv"]) == ("gesichert", neu)
    zeilen = list(a.csv.DictReader(tab.open(encoding="utf-8")))
    assert [(r["id"], r["url"], r["archiv"]) for r in zeilen] == [("hamm-2026-013", "https://example.org/beleg", neu)]


def test_beleg_sichern_nutzt_kopie_vom_fundtag_ohne_neu_anzustossen(tmp_path):
    s = _Sitzung(cdx=[["timestamp", "original"], [_stempel(), "https://example.org/beleg"]])
    z = a.beleg_sichern(s, "w-1", "https://example.org/beleg", tmp_path / "b.csv")
    assert (z["status"], s.gespeichert) == ("vorhanden", False)


def test_beleg_sichern_fehlschlag_wird_vermerkt(tmp_path, monkeypatch):
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    z = a.beleg_sichern(_Sitzung(), "w-1", "https://example.org/beleg", tmp_path / "b.csv")
    assert (z["status"], z["archiv"]) == ("speichern_fehlgeschlagen", "")


# --- GU-BA 22.11.2026: als Beleg zählt nur eine Kopie vom Fundtag (bremen-030 bekam eine Liste von 2023) ---

BELEG = "https://example.org/liste"


def test_beleg_alte_kopie_wird_neu_gesichert(tmp_path, monkeypatch):
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    neu = f"https://web.archive.org/web/{_stempel()}/{BELEG}"
    s = _Sitzung(cdx=[["timestamp", "original"], ["20231212162203", BELEG]], speichern_ziel=neu)
    z = a.beleg_sichern(s, "w-1", BELEG, tmp_path / "b.csv")
    assert (z["status"], z["archiv"], s.gespeichert) == ("gesichert", neu, True)


def test_beleg_kopie_von_vor_zwei_tagen_ist_schon_zu_alt(tmp_path, monkeypatch):
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    alt = _stempel(tage_her=2)
    s = _Sitzung(cdx=[["timestamp", "original"], [alt, BELEG]])
    z = a.beleg_sichern(s, "w-1", BELEG, tmp_path / "b.csv")
    assert (z["status"], s.gespeichert) == ("vorhanden_veraltet", True)
    assert z["archiv"] == f"https://web.archive.org/web/{alt}/{BELEG}"


def test_beleg_speichern_liefert_alte_kopie_gilt_nicht_als_gesichert(tmp_path, monkeypatch):
    # Save Page Now leitet mitunter auf einen älteren Abzug um, statt einen neuen zu machen.
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    alt = f"https://web.archive.org/web/20231212162203/{BELEG}"
    z = a.beleg_sichern(_Sitzung(speichern_ziel=alt), "w-1", BELEG, tmp_path / "b.csv")
    assert (z["status"], z["archiv"]) == ("vorhanden_veraltet", alt)


def test_beleg_speichern_bricht_ab_alte_kopie_bleibt_als_veraltet_sichtbar(tmp_path, monkeypatch):
    class Abbruch(_Sitzung):
        def get(self, url, **kw):
            if "/save/" in url:
                raise a.requests.Timeout
            return super().get(url, **kw)

    s = Abbruch(cdx=[["timestamp", "original"], ["20231212162203", BELEG]])
    z = a.beleg_sichern(s, "w-1", BELEG, tmp_path / "b.csv")
    assert (z["status"], z["archiv"]) == ("fehler Timeout", f"https://web.archive.org/web/20231212162203/{BELEG}")


def test_vom_fundtag_rechnet_utc_stempel_in_den_ortstag_um():
    lokal = datetime(2026, 11, 22, 0, 30).astimezone()
    stempel = lokal.astimezone(timezone.utc).strftime("%Y%m%d%H%M%S")
    assert a.vom_fundtag(f"https://web.archive.org/web/{stempel}/{BELEG}", lokal.date())
    assert a.vom_fundtag(f"https://web.archive.org/web/{stempel}id_/{BELEG}", lokal.date())


def test_vom_fundtag_ohne_vollen_stempel_gilt_nicht():
    tag = datetime(2026, 11, 22).date()
    for archiv in ("", f"https://web.archive.org/web/2026/{BELEG}", f"https://web.archive.org/web/20261399000000/{BELEG}"):
        assert not a.vom_fundtag(archiv, tag)


def test_main_beleg_mit_nur_alter_kopie_meldet_exit_1(tmp_path, monkeypatch):
    monkeypatch.setattr(a, "PAUSE_SPEICHERN", 0)
    s = _Sitzung(cdx=[["timestamp", "original"], ["20231212162203", BELEG]])
    s.headers = {}
    monkeypatch.setattr(a.requests, "Session", lambda: s)
    assert a.main([str(tmp_path), "--beleg", "w-1", BELEG, "--beleg-tabelle", str(tmp_path / "b.csv")]) == 1
