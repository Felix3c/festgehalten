"""Verfall: Welche offenen Wetten erreichen bald ihre Frist? (FORMAT.md §1.1, §2.3)

Eine offene Wette verfällt nach `verfall_am`. Fehlt das Feld, gilt `pruefung_am` + 2 Jahre.
Bisher prüfte das niemand: Ohne diese Warnung bliebe eine Wette ohne Beleg still „offen“, und
die Rechenschaft der Stadt stünde auf einer falschen 0 (Frage 644, Felix 01.11.2026).

Das Werkzeug meldet nur. Es schreibt nichts, braucht kein Netz und setzt nie `ausgang: verfallen`:
Das geht nur mit Vermerk, was gesucht wurde (FORMAT.md §2.3).

Aufruf:  python werkzeuge/verfall.py buecher [--tage 60] [--heute JJJJ-MM-TT]
Exit 1, wenn eine Wette schon abgelaufen ist oder kein Datum hat, sonst 0.
"""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "generator"))

from wettbuch import bewerten, lesen  # noqa: E402

VORLAUF_TAGE = 60
JAHRE_BIS_VERFALL = 2


def _datum(wert) -> date | None:
    if isinstance(wert, date):
        return wert
    return date.fromisoformat(str(wert)) if wert else None


def _plus_jahre(tag: date, jahre: int) -> date:
    try:
        return tag.replace(year=tag.year + jahre)
    except ValueError:  # 29. Februar, Zieljahr ohne Schalttag
        return tag.replace(year=tag.year + jahre, day=28)


def ablauf(w: dict) -> date | None:
    """Letzter Tag der Wette: `verfall_am`, sonst `pruefung_am` + 2 Jahre, sonst None."""
    eigenes = _datum(w.get("verfall_am"))
    if eigenes:
        return eigenes
    pruefung = _datum(w.get("pruefung_am"))
    return _plus_jahre(pruefung, JAHRE_BIS_VERFALL) if pruefung else None


def faellig(wetten: list[dict], heute: date, tage: int = VORLAUF_TAGE) -> dict[str, list[dict]]:
    """Teilt die offenen Wetten in bald, abgelaufen und ohne_datum, je nach Frist sortiert."""
    erg: dict[str, list[dict]] = {"bald": [], "abgelaufen": [], "ohne_datum": []}
    for w in wetten:
        if bewerten.wette_bewerten(w)["status"] != "offen":
            continue
        frist = ablauf(w)
        if frist is None:
            erg["ohne_datum"].append({"id": w.get("id"), "frage": w.get("frage", "")})
            continue
        rest = (frist - heute).days
        if rest > tage:
            continue
        zeile = {"id": w.get("id"), "frage": w.get("frage", ""), "frist": frist, "tage": rest}
        erg["abgelaufen" if rest < 0 else "bald"].append(zeile)
    for schluessel in ("bald", "abgelaufen"):
        erg[schluessel].sort(key=lambda z: (z["frist"], str(z["id"])))
    return erg


def _zeile(z: dict) -> str:
    return f"- {z['frist']:%d.%m.%Y} ({abs(z['tage'])} Tage) {z['id']}: {z['frage']}"


def bericht(erg: dict[str, list[dict]], heute: date, tage: int) -> str:
    aus = [f"# Verfall, Stand {heute:%d.%m.%Y}, Vorlauf {tage} Tage", ""]
    if not any(erg.values()):
        return "\n".join(aus + ["Keine offene Wette im Vorlauf."])
    if erg["abgelaufen"]:
        aus += [f"## Schon abgelaufen ({len(erg['abgelaufen'])})", ""]
        aus += [_zeile(z) for z in erg["abgelaufen"]] + [""]
    if erg["bald"]:
        aus += [f"## Läuft bald ab ({len(erg['bald'])})", ""]
        aus += [_zeile(z) for z in erg["bald"]] + [""]
    if erg["ohne_datum"]:
        aus += [f"## Ohne Datum ({len(erg['ohne_datum'])})", ""]
        aus += [f"- {z['id']}: {z['frage']}" for z in erg["ohne_datum"]] + [""]
    return "\n".join(aus).rstrip()


def _alle_wetten(ordner: list[Path]) -> list[dict]:
    wetten: list[dict] = []
    for o in ordner:
        for buch_md in sorted(o.glob("*/BUCH.md")):
            wetten.extend(lesen.buch_lesen(buch_md.parent)["wetten"])
    return wetten


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("ordner", nargs="+", type=Path, help="Ordner mit Büchern (je Unterordner eine BUCH.md)")
    ap.add_argument("--tage", type=int, default=VORLAUF_TAGE, help="Vorlauf in Tagen")
    ap.add_argument("--heute", type=date.fromisoformat, default=None, help="Stichtag, sonst heute")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    heute = a.heute or date.today()
    erg = faellig(_alle_wetten(a.ordner), heute, a.tage)
    print(bericht(erg, heute, a.tage))
    return 1 if erg["abgelaufen"] or erg["ohne_datum"] else 0


if __name__ == "__main__":
    sys.exit(main())
