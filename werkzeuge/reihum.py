"""Reihum: Welches Buch war am längsten nicht dran, welches ist gerade gesperrt?

Anlass (08.11.2026): Die Läufe „Guard reihum“ schrieben ihren Stand an drei Orte (ALLEIN.md,
wettbuch/NAECHSTE-SCHRITTE.md, Notiz im Belege-Ordner). Bielefeld lief darum am 08.11. zweimal,
Stuttgart wurde trotz Sperre wieder angefasst.

Dieses Werkzeug liest nur die Belege-Ordner `~/wettbuch-notizen/<buch>-belege/`. Letzter Durchgang =
das neueste Datum aus den Namen der direkten Unterordner/Dateien (scan-, live-, roh- …) oder ihrer
Änderungszeit, je nachdem, was später ist. Gesperrte Bücher stehen von Hand in
`~/wettbuch-notizen/REIHUM-GESPERRT.txt` (Zeilen `buch | TT.MM.JJJJ | Grund`, `#` = Kommentar) und
rutschen ans Ende. Bücher, deren letzte Notiz „nächster Blick ab …“ sagt, stehen in
`~/wettbuch-notizen/REIHUM-WARTEN.txt` (Zeilen `buch | JJJJ-MM-TT | Grund`) und stehen bis zu diesem Tag
hinter den übrigen, vor den gesperrten (Anlass 08.11.2026 abends: die obersten vier Bücher warteten alle
bis ~13.11., zwei Läufe fanden nichts). Belege-Ordner ohne Buch (nur Stufe-1-Prüfung, z. B. Lissabon) stehen als „NUR KANDIDAT“ hinter
den Büchern. Freitext-Notizen werden nicht nach Sperren durchsucht: sie nennen oft Sperren
anderer Städte oder einzelner Seiten (Probe 08.11.: 19 Treffer, die meisten falsch).

Vor dem Lesen eines Buchs: `--offen <buch>` zeigt alle offenen Wetten mit Frage und Prüftag. Jede neue
Meldung wird dagegen gehalten, bevor „keine Wette“ notiert wird (Anlass 22.11.2026: bremen-003,
ki-005 und bund-015 waren gelesen und trotzdem übersehen; luxemburg-002: Datum in einer bekannten
Liste still geändert, verglichen waren nur die Links).

Das Werkzeug meldet nur, schreibt nichts, braucht kein Netz.

Aufruf:  python werkzeuge/reihum.py [~/wettbuch-notizen] [--heute JJJJ-MM-TT] [--top N]
         python werkzeuge/reihum.py --offen BUCH [BUCH …]
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime
from pathlib import Path

from prueftage import _datum, _wetten_im_buch

DATUM = re.compile(r"(20\d\d)-(\d\d)-(\d\d)")
SPERRDATEI = "REIHUM-GESPERRT.txt"
WARTEDATEI = "REIHUM-WARTEN.txt"
# Besuch jünger als so viele Stunden: im Bericht markiert (Anlass 13.11.2026, Nachtläufe nahmen
# Bücher, die erst 2 h vorher gelesen waren, weil „1 Tag“ nur Kalendertage zählt).
FRISCH_STUNDEN = 12
# Belege-Ordner, die anders heißen als ihr Buch.
ALIAS = {"neapel": "napoli"}
OFFEN_HINWEIS = ("\nVOR dem Lesen: python werkzeuge/reihum.py --offen <buch>\n"
                 "Jede neue Meldung und jede geänderte Zeile einer Liste dagegen halten, erst dann „keine Wette“ notieren.")


def _datum_im_namen(name: str) -> date | None:
    m = DATUM.search(name)
    if not m:
        return None
    try:
        return date(int(m[1]), int(m[2]), int(m[3]))
    except ValueError:
        return None


def letzter_gang(ordner: Path) -> date | None:
    """Neuestes Datum aus Namen oder Änderungszeit der direkten Kinder; None, wenn leer."""
    daten = []
    for kind in ordner.iterdir():
        if d := _datum_im_namen(kind.name):
            daten.append(d)
        daten.append(date.fromtimestamp(kind.stat().st_mtime))
    return max(daten) if daten else None


def letzter_zeitpunkt(ordner: Path) -> datetime | None:
    """Wie letzter_gang, aber mit Uhrzeit (Änderungszeit; Datum im Namen zählt als 00:00)."""
    zeiten = []
    for kind in ordner.iterdir():
        if d := _datum_im_namen(kind.name):
            zeiten.append(datetime(d.year, d.month, d.day))
        zeiten.append(datetime.fromtimestamp(kind.stat().st_mtime))
    return max(zeiten) if zeiten else None


def sperrliste(datei: Path) -> dict[str, str]:
    if not datei.exists():
        return {}
    gesperrt = {}
    for zeile in datei.read_text(encoding="utf-8").splitlines():
        zeile = zeile.strip()
        if not zeile or zeile.startswith("#"):
            continue
        teile = [t.strip() for t in zeile.split("|")]
        gesperrt[teile[0]] = teile[2] if len(teile) > 2 else "gesperrt"
    return gesperrt


def warteliste(datei: Path) -> dict[str, tuple[date, str]]:
    """Zeilen `buch | JJJJ-MM-TT | Grund`; Zeilen ohne gültiges Datum werden übergangen."""
    if not datei.exists():
        return {}
    warten = {}
    for zeile in datei.read_text(encoding="utf-8").splitlines():
        teile = [t.strip() for t in zeile.strip().split("|")]
        if not teile[0] or teile[0].startswith("#") or len(teile) < 2:
            continue
        try:
            ab = date.fromisoformat(teile[1])
        except ValueError:
            continue
        warten[teile[0]] = (ab, teile[2] if len(teile) > 2 else "wartet")
    return warten


def buecher_finden(home: Path) -> set[str]:
    """Namen aller Bücher: ~/wettbuch/buecher/<name> und Worktrees ~/wettbuch-<name>."""
    namen = {d.name for d in (home / "wettbuch" / "buecher").glob("*") if d.is_dir()}
    namen |= {d.name.removeprefix("wettbuch-") for d in home.glob("wettbuch-*") if d.is_dir()}
    return namen | {ALIAS[n] for n in namen if n in ALIAS}


def offene_wetten(home: Path, buch: str) -> list[dict] | None:
    """Alle offenen Wetten eines Buchs, auch noch nicht fällige; None, wenn es das Buch nicht gibt.

    master geht vor: alte Zweige halten längst aufgelöste Wetten offen.
    """
    namen = [buch] + [a for a, b in ALIAS.items() if b == buch]
    orte = [home / "wettbuch" / "buecher" / n for n in namen]
    orte += [home / f"wettbuch-{n}" / "buecher" / n for n in namen]
    ordner = next((o for o in orte if (o / "BUCH.md").exists()), None)
    if ordner is None:
        return None
    offen = [w for w in _wetten_im_buch(ordner) if w.get("ausgang") is None and not w.get("ersetzt_durch")]
    return sorted(offen, key=lambda w: (_datum(w.get("pruefung_am")) or date.max, str(w["id"])))


def offen_bericht(buch: str, wetten: list[dict]) -> str:
    out = [f"{buch}: {len(wetten)} offene Wetten. Jede neue Meldung dagegen halten, auch vor dem Prüftag."]
    for w in wetten:
        tag = _datum(w.get("pruefung_am"))
        wann = f"{tag:%d.%m.%Y}" if tag else "ohne Tag  "
        out.append(f"  {wann}  {w['id']}  {w.get('frage', '')}")
    return "\n".join(out)


def uebersicht(wurzel: Path, heute: date, gesperrt: dict[str, str],
               buecher: set[str] | None = None,
               warten: dict[str, tuple[date, str]] | None = None,
               jetzt: datetime | None = None) -> list[dict]:
    """buecher=None: jeder Belege-Ordner gilt als Buch (für Tests ohne Repo)."""
    jetzt = jetzt or datetime.now()
    zeilen = []
    for ordner in sorted(wurzel.glob("*-belege")):
        if not ordner.is_dir():
            continue
        buch = ordner.name.removesuffix("-belege")
        zuletzt = letzter_gang(ordner)
        ab = (warten or {}).get(buch)
        genau = letzter_zeitpunkt(ordner)
        stunden = int((jetzt - genau).total_seconds() // 3600) if genau else None
        zeilen.append({
            "buch": buch,
            "zuletzt": zuletzt,
            "tage": (heute - zuletzt).days if zuletzt else None,
            "sperre": gesperrt.get(buch),
            "kandidat": buecher is not None and buch not in buecher,
            "wartet_bis": ab[0] if ab and ab[0] > heute else None,
            "genau": genau,
            "stunden": stunden,
        })
    # Bücher vor bloßen Kandidaten, gesperrte ans Ende; darin: nie gelaufen zuerst, dann älteste
    # (am selben Tag nach Uhrzeit).
    return sorted(zeilen, key=lambda z: (z["sperre"] is not None, z["wartet_bis"] is not None,
                                         z["kandidat"],
                                         z["zuletzt"] or date.min, z["genau"] or datetime.min,
                                         z["buch"]))


def bericht(zeilen: list[dict], top: int | None = None) -> str:
    out = ["Tage  zuletzt     Buch"]
    for z in zeilen[:top] if top else zeilen:
        tage = "nie" if z["tage"] is None else str(z["tage"])
        wann = z["zuletzt"].strftime("%d.%m.%Y") if z["zuletzt"] else "-"
        if z["sperre"]:
            marke = f"  GESPERRT: {z['sperre']}"
        elif z.get("wartet_bis"):
            marke = f"  WARTET BIS {z['wartet_bis'].strftime('%d.%m.')}"
        elif z.get("kandidat"):
            marke = "  NUR KANDIDAT (kein Buch)"
        elif z["tage"] == 0:
            marke = "  HEUTE SCHON"
        elif z.get("stunden") is not None and z["stunden"] < FRISCH_STUNDEN:
            marke = f"  VOR {z['stunden']} STD."
        else:
            marke = ""
        out.append(f"{tage:>4}  {wann:<10}  {z['buch']}{marke}")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("wurzel", nargs="?", default=str(Path.home() / "wettbuch-notizen"))
    ap.add_argument("--heute", type=date.fromisoformat, default=date.today())
    ap.add_argument("--top", type=int, default=None)
    ap.add_argument("--offen", nargs="+", metavar="BUCH", help="offene Wetten dieser Bücher zeigen")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if a.offen:
        fehlt = False
        for buch in a.offen:
            wetten = offene_wetten(Path.home(), buch)
            if wetten is None:
                print(f"Kein Buch „{buch}“ gefunden.", file=sys.stderr)
                fehlt = True
            else:
                print(offen_bericht(buch, wetten))
        return 2 if fehlt else 0
    wurzel = Path(a.wurzel)
    buecher = buecher_finden(Path.home())
    print(bericht(uebersicht(wurzel, a.heute, sperrliste(wurzel / SPERRDATEI), buecher,
                             warteliste(wurzel / WARTEDATEI)), a.top))
    print(OFFEN_HINWEIS)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
