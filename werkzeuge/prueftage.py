"""Prüftage: Welche offenen Wetten haben ihren Prüftag erreicht, auch auf eigenen Zweigen?

Anlass (06.11.2026): Leeds 001–005 lag auf dem Zweig `buch-leeds` (Worktree `~/wettbuch-leeds`).
Die Tagesprüfung las nur `~/wettbuch/buecher` und sah fünf Prüftage nicht. Dieses Werkzeug liest
beliebig viele Bücher-Ordner, etwa alle Worktrees, und meldet jede offene Wette mit
`pruefung_am` <= heute einmal, mit allen Orten, an denen sie liegt.

Liegt dieselbe Wette an mehreren Orten und ist sie an einem davon aufgelöst, gilt sie als erledigt
(ein alter Probe-Zweig hält sonst längst geprüfte Wetten offen).

Das Werkzeug meldet nur, schreibt nichts, braucht kein Netz.

Jede Zeile sagt „angesehen: ja/nein“: ja, wenn am oder nach dem Prüftag ein Vermerk steht.
Nie angesehene stehen oben (Frage 812, 27.11.2026).

Aufruf:  python werkzeuge/prueftage.py ~/wettbuch/buecher ~/wettbuch-*/buecher [--nur-eigene] [--heute JJJJ-MM-TT]
Mit --nur-eigene liest es je Worktree `wettbuch-<stadt>` nur das eigene Buch (wenige Sekunden statt
~2 Minuten). Zeilen mit „NUR ZWEIG“ liegen nicht in master und fehlen sonst in der Tagesprüfung.
Exit 1, wenn mindestens ein Prüftag erreicht ist, sonst 0.
"""
from __future__ import annotations

import argparse
import html
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "generator"))

from wettbuch import lesen  # noqa: E402

WOCHENTAG = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def _datum(wert) -> date | None:
    if isinstance(wert, date):
        return wert
    return date.fromisoformat(str(wert)) if wert else None


def faellige(funde: list[tuple[str, dict]], heute: date) -> list[dict]:
    """funde = [(quelle, wette), …]. Gibt je Wetten-ID eine Zeile, sortiert nach Prüftag und ID."""
    erledigt: set[str] = set()
    zeilen: dict[str, dict] = {}
    for quelle, w in funde:
        wid = str(w.get("id"))
        # ersetzt (FORMAT.md §1.3.3) wird nie aufgelöst, zählt also wie erledigt
        if w.get("ausgang") is not None or w.get("ersetzt_durch"):
            erledigt.add(wid)
            continue
        tag = _datum(w.get("pruefung_am"))
        if tag is None or tag > heute:
            continue
        zeile = zeilen.setdefault(wid, {"id": wid, "frage": w.get("frage", ""),
                                        "pruefung_am": tag, "quellen": [], "angesehen": False})
        if quelle not in zeile["quellen"]:
            zeile["quellen"].append(quelle)
        if _angesehen(w, tag):
            zeile["angesehen"] = True
    erg = [z for wid, z in zeilen.items() if wid not in erledigt]
    # Nie angesehene zuerst (Frage 812): am 01.11. lagen sechs davon 25 Tage zwischen 113 anderen
    return sorted(erg, key=lambda z: (z["angesehen"], z["pruefung_am"], z["id"]))


def _angesehen(w: dict, tag: date) -> bool:
    """Steht am oder nach dem Prüftag mindestens ein Vermerk (jemand hat nachgesehen)?"""
    for v in w.get("vermerke") or []:
        am = _datum(v.get("am")) if isinstance(v, dict) else None
        if am is not None and am >= tag:
            return True
    return False


HAUPT = "wettbuch"  # Ordnername der Hauptkopie (master); alle anderen sind Worktrees


def bericht(erg: list[dict], heute: date, haupt: str = HAUPT) -> str:
    aus = [f"# Prüftage erreicht, Stand {heute:%d.%m.%Y}", ""]
    if not erg:
        return "\n".join(aus + ["Keine offene Wette mit erreichtem Prüftag."])
    nie = sum(1 for z in erg if not z.get("angesehen"))
    aus.append(f"{len(erg)} offene Wette(n), {nie} davon seit dem Prüftag nie angesehen (stehen oben):")
    aus.append("")
    for z in erg:
        ueber = (heute - z["pruefung_am"]).days
        wann = "heute" if ueber == 0 else f"{ueber} Tage über"
        zweig = "" if haupt in z["quellen"] else " NUR ZWEIG"
        gesehen = "angesehen: ja" if z.get("angesehen") else "angesehen: nein"
        aus.append(f"- {z['pruefung_am']:%d.%m.%Y} ({wann}, {gesehen}){zweig} {z['id']} [{', '.join(z['quellen'])}]: {z['frage']}")
    return "\n".join(aus)


def woche(funde: list[tuple[str, dict]], heute: date, tage: int = 7, haupt: str = HAUPT) -> list[dict]:
    """Offene Wetten aus master mit Prüftag heute bis heute + tage - 1 (Seite „Diese Woche wird geprüft“).

    Nur master: Bücher ohne Erlaubnis (Leeds, Łódź, Gdańsk, Bordeaux, Nantes) liegen nur auf Zweigen,
    ihr Text darf nicht auf eine Seite.
    """
    ende = heute + timedelta(days=tage - 1)
    erledigt = {str(w.get("id")) for _, w in funde
                if w.get("ausgang") is not None or w.get("ersetzt_durch") or w.get("zurueckgezogen")}
    zeilen: dict[str, dict] = {}
    for quelle, w in funde:
        wid = str(w.get("id"))
        tag = _datum(w.get("pruefung_am"))
        if quelle != haupt or wid in erledigt or tag is None or not heute <= tag <= ende:
            continue
        zeilen.setdefault(wid, {"id": wid, "frage": w.get("frage", ""), "pruefung_am": tag,
                                "buch": w.get("_buch", ""), "institution": w.get("institution", "")})
    return sorted(zeilen.values(), key=lambda z: (z["pruefung_am"], z["id"]))


def woche_html(erg: list[dict], heute: date, tage: int = 7) -> str:
    """Eigenständige Seite für site/, Links relativ zu site/ (<buch>/wette/<id>.html)."""
    ende = heute + timedelta(days=tage - 1)
    e = html.escape
    kopf = (f"{WOCHENTAG[heute.weekday()]} {heute:%d.%m.%Y} bis "
            f"{WOCHENTAG[ende.weekday()]} {ende:%d.%m.%Y}")
    aus = ['<!doctype html>', '<html lang="de"><head><meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           '<title>Diese Woche wird geprüft · festgehalten</title>',
           '<link rel="stylesheet" href="stil.css"></head>', '<body>',
           '<p class="mute"><a href="index.html">festgehalten</a></p>',
           '<h1>Diese Woche wird geprüft</h1>',
           f'<p class="mute">{kopf} · Stand {heute:%d.%m.%Y}</p>',
           '<p>Diese Wetten haben in den nächsten sieben Tagen ihren Prüftag. An dem Tag wird '
           'nachgeschaut, ob eingetreten ist, was angekündigt wurde. Das Ergebnis steht danach auf '
           'der Seite der Wette.</p>',
           '<p class="mute">Die Liste entsteht nur beim Hochladen neu. Es gilt der Zeitraum oben.</p>']
    if not erg:
        aus.append("<p>In diesen sieben Tagen wird keine Wette geprüft.</p>")
    else:
        aus.append('<table><tr><th>Prüftag</th><th>Wette</th><th>Wer hat es gesagt</th></tr>')
        for z in erg:
            tag = f"{WOCHENTAG[z['pruefung_am'].weekday()]} {z['pruefung_am']:%d.%m.%Y}"
            link = f"{e(z['buch'])}/wette/{e(z['id'])}.html"
            aus.append(f'<tr><td>{tag}</td><td><a href="{link}">{e(str(z["frage"]))}</a></td>'
                       f'<td>{e(str(z["institution"]))}</td></tr>')
        aus.append("</table>")
    aus += ["</body></html>", ""]
    return "\n".join(aus)


def startseite_verlinken(index: Path, seite: str) -> None:
    """Link unter die Überschrift der gebauten Startseite, genau einmal."""
    text = index.read_text(encoding="utf-8")
    link = f'<a href="{html.escape(seite)}">Diese Woche wird geprüft</a>'
    if link in text:
        return
    if "</h1>" not in text:
        raise ValueError(f"{index}: keine Überschrift für den Link gefunden")
    zwischen = index.with_suffix(".tmp")
    zwischen.write_text(text.replace("</h1>", f"</h1><p>{link}</p>", 1), encoding="utf-8")
    zwischen.replace(index)


_LADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def _kopf(pfad: Path) -> dict | None:
    """Nur den YAML-Kopf lesen (schnell, C-Lader); wie lesen.buch_lesen, aber ohne Text.

    Bei ~70 Worktrees sind es über 46.000 Dateien; der volle Leser brauchte über 2 Minuten.
    """
    roh = pfad.read_text(encoding="utf-8")
    if not roh.startswith("---"):
        return None
    teile = roh.split("\n---", 1)
    if len(teile) < 2:
        return None
    kopf = yaml.load(teile[0][3:], Loader=_LADER)
    return kopf if isinstance(kopf, dict) else None


def _wetten_im_buch(buch: Path) -> list[dict]:
    wetten = []
    for pfad in sorted(buch.rglob("*.md")):
        if pfad.name in lesen.AUSGESCHLOSSEN or "docs" in pfad.relative_to(buch).parts:
            continue
        try:
            kopf = _kopf(pfad)
        except yaml.YAMLError as e:
            print(f"WARNUNG {pfad}: YAML ungültig ({e.__class__.__name__})", file=sys.stderr)
            continue
        if kopf and "id" in kopf:
            kopf.setdefault("_buch", buch.name)
            wetten.append(kopf)
    return wetten


def _funde(ordner: list[Path], nur_eigene: bool = False) -> list[tuple[str, dict]]:
    """nur_eigene: In einem Worktree `wettbuch-<stadt>` nur `buecher/<stadt>` lesen.

    Die übrigen Bücher dort sind ältere Kopien aus master (schnell: ~70 statt ~46.000 Dateien).
    """
    funde: list[tuple[str, dict]] = []
    for o in ordner:
        quelle = o.resolve().parent.name
        muster = "*/BUCH.md"
        if nur_eigene and quelle.startswith(HAUPT + "-"):
            muster = quelle[len(HAUPT) + 1:] + "/BUCH.md"
        for buch_md in sorted(o.glob(muster)):
            funde.extend((quelle, w) for w in _wetten_im_buch(buch_md.parent))
    return funde


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("ordner", nargs="+", type=Path, help="Bücher-Ordner (je Unterordner eine BUCH.md)")
    ap.add_argument("--nur-eigene", action="store_true",
                    help="in Worktrees wettbuch-<stadt> nur das Buch <stadt> lesen")
    ap.add_argument("--heute", type=date.fromisoformat, default=None, help="Stichtag, sonst heute")
    ap.add_argument("--woche-html", type=Path, default=None,
                    help="zusätzlich die Seite „Diese Woche wird geprüft“ hierhin schreiben (nur master)")
    ap.add_argument("--nur-seite", action="store_true",
                    help="für den Seitenbau: der eine Ordner gilt als master, Startseite verlinken, Exit 0")
    a = ap.parse_args(argv)
    if a.nur_seite and (len(a.ordner) != 1 or not a.woche_html or not a.ordner[0].is_dir()):
        ap.error("--nur-seite braucht genau einen vorhandenen Ordner und --woche-html")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    heute = a.heute or date.today()
    funde = _funde([o for o in a.ordner if o.is_dir()], a.nur_eigene)
    erg = faellige(funde, heute)
    if a.woche_html:
        a.woche_html.parent.mkdir(parents=True, exist_ok=True)
        zwischen = a.woche_html.with_suffix(".tmp")
        # Auf GitHub heißt die Kopie festgehalten/, nicht wettbuch/
        haupt = a.ordner[0].resolve().parent.name if a.nur_seite else HAUPT
        zwischen.write_text(woche_html(woche(funde, heute, haupt=haupt), heute), encoding="utf-8")
        zwischen.replace(a.woche_html)
        if a.nur_seite:
            startseite_verlinken(a.woche_html.parent / "index.html", a.woche_html.name)
            return 0
    print(bericht(erg, heute))
    return 1 if erg else 0


if __name__ == "__main__":
    sys.exit(main())
