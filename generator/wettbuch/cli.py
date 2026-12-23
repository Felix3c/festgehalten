"""Einstieg (als Befehl `festgehalten` oder `python -m wettbuch`):
    festgehalten neu   <buch-ordner> [--stadt "Name"]
    festgehalten bauen <buch-ordner> <ausgabe-ordner> [--pruefen] [--zitate <archiv-quellen.csv>]
    festgehalten alle  <buecher-ordner> <ausgabe-ordner> [--pruefen] [--repo owner/name] [--url https://…/]
                       [--seiten <ordner>]   (freie Seiten wie Impressum, verlinkt in jeder Fußzeile)
                       [--zitate <archiv-quellen.csv>]   (warnt bei nicht wörtlichen Zitaten ohne Vermerk)"""
from __future__ import annotations

import subprocess
import sys
from datetime import datetime
from pathlib import Path

from . import bewerten, feed, lesen, neu, pruefen, seiten, sitemap, sprache

HILFE = (
    "Aufruf: festgehalten neu   <buch-ordner> [--stadt \"Name\"]\n"
    "        festgehalten bauen <buch-ordner> <ausgabe-ordner> [--pruefen]\n"
    "        festgehalten alle  <buecher-ordner> <ausgabe-ordner> [--pruefen] [--repo owner/name] [--url https://…/]\n"
    "                           [--seiten <ordner>] [--zitate <archiv-quellen.csv>]\n"
    "(python -m wettbuch … geht ebenso)"
)


def _neu(ziel: Path, stadt: str | None) -> int:
    try:
        pfade = neu.buch_anlegen(ziel, stadt)
    except FileExistsError as e:
        print(str(e), file=sys.stderr)
        return 1
    for p in pfade:
        print(f"  {p.relative_to(ziel)}")
    print(f"OK: Gerüst in {ziel}. Jetzt BUCH.md und die Beispielwette ausfüllen, dann:")
    print(f"    festgehalten bauen {ziel} site")
    return 0


def _warnungen_zeigen(zeilen: list[str]) -> None:
    for z in zeilen:
        print(f"Warnung: {z}", file=sys.stderr)
    if zeilen:
        n = len(zeilen)
        print(f"{n} Warnung{'en' if n != 1 else ''} (Wortlaut nicht belegt, Vermerk fehlt; Bau läuft weiter).",
              file=sys.stderr)


def _bauen(buch_ordner: Path, ausgabe: Path, nur_pruefen: bool, url: str | None = None,
           nicht_woertlich: set[str] | None = None) -> int:
    try:
        buch = lesen.buch_lesen(buch_ordner)
    except lesen.LeseFehler as e:
        print(f"{e.datei}: kopf — {e.text}", file=sys.stderr)
        print("1 Fehler, nichts geschrieben.", file=sys.stderr)
        return 1

    fehler = pruefen.buch_pruefen(buch)
    if fehler:
        for f in fehler:
            print(f"{f.datei}: {f.feld} — {f.text}", file=sys.stderr)
        print(f"{len(fehler)} Fehler, nichts geschrieben.", file=sys.stderr)
        return 1

    if nicht_woertlich is not None:
        _warnungen_zeigen([f"{w.datei}: {w.feld} — {w.text}"
                           for w in pruefen.zitat_warnungen(buch, nicht_woertlich)])

    n = len(buch["wetten"])
    plural = "n" if n != 1 else ""
    if nur_pruefen:
        print(f"OK: {n} Wette{plural}, keine Fehler.")
        return 0

    bewertet = bewerten.buch_bewerten(buch)
    build_zeit = datetime.now().strftime("%Y-%m-%d %H:%M")
    try:
        pfade = seiten.seiten_schreiben(buch["meta"], bewertet, ausgabe, build_zeit, url=url)
    except seiten.SlugKollision as e:
        print(f"seiten: institution — {e}", file=sys.stderr)
        print("1 Fehler, nichts geschrieben.", file=sys.stderr)
        return 1
    print(f"OK: {n} Wette{plural}, {len(pfade)} Dateien nach {ausgabe}")
    return 0


def _unterbuecher(buecher_ordner: Path) -> list[Path]:
    if not buecher_ordner.is_dir():
        return []
    return sorted(
        (p for p in buecher_ordner.iterdir() if p.is_dir() and (p / "BUCH.md").exists()),
        key=lambda p: p.name,
    )


def _slug_kollision(bewertet: dict) -> str | None:
    slugs: dict[str, str] = {}
    for w in bewertet["wetten"]:
        inst = w["institution"]
        s = seiten.slug(inst)
        if s in slugs and slugs[s] != inst:
            return f"Slug-Kollision: {inst!r} und {slugs[s]!r} ergeben beide {s!r}"
        slugs[s] = inst
    return None


def _git_ausgabe(ordner: Path, *args: str) -> str | None:
    """Führt einen git-Befehl im gegebenen Ordner aus und liefert die getrimmte
    Ausgabe zurück, oder None bei Fehler (kein Git, kein Repo, o.ä.)."""
    try:
        r = subprocess.run(["git", *args], cwd=ordner, capture_output=True, text=True, check=True)
        return r.stdout.strip() or None
    except (OSError, subprocess.CalledProcessError):
        return None


def _zweig(ordner: Path) -> str:
    """Ermittelt den Git-Zweig des Bücher-Ordners: erst der aktuelle Branch,
    bei losgelöstem HEAD ersatzweise der Default-Branch des Remote (origin/HEAD),
    sonst "main" als letzter Rückfall."""
    z = _git_ausgabe(ordner, "rev-parse", "--abbrev-ref", "HEAD")
    if z and z != "HEAD":
        return z

    z = _git_ausgabe(ordner, "rev-parse", "--abbrev-ref", "origin/HEAD")
    if z:
        return z.removeprefix("origin/") or "main"

    return "main"


def _bucheintrag(name: str, meta: dict, repo: str | None, zweig: str) -> dict:
    return {
        "ordner": name,
        "titel": str(meta.get("titel", name)),
        "institution": meta.get("institution"),
        "halter": meta.get("halter"),
        "kontakt": meta.get("kontakt"),
        "einreichung": meta.get("einreichung"),
        "repo": repo,
        "zweig": zweig,
        "pfad": f"buecher/{name}/wetten",
        "sammelbuch": bool(meta.get("sammelbuch", False)),
    }


def _alle(buecher_ordner: Path, ausgabe: Path, nur_pruefen: bool, repo: str | None,
          url: str | None = None, seiten_ordner: Path | None = None,
          nicht_woertlich: set[str] | None = None) -> int:
    unterordner = _unterbuecher(buecher_ordner)
    if not unterordner:
        print(f"{buecher_ordner}: keine Unterordner mit BUCH.md gefunden", file=sys.stderr)
        return 1

    fehler_gesamt: list[str] = []
    warnungen: list[str] = []
    gute: list[tuple[str, dict, dict]] = []

    for pfad in unterordner:
        name = pfad.name
        try:
            buch = lesen.buch_lesen(pfad)
        except lesen.LeseFehler as e:
            fehler_gesamt.append(f"{name}/{e.datei}: kopf — {e.text}")
            continue

        fehler = pruefen.buch_pruefen(buch)
        if fehler:
            for f in fehler:
                fehler_gesamt.append(f"{name}/{f.datei}: {f.feld} — {f.text}")
            continue

        if nicht_woertlich is not None:
            warnungen += [f"{name}/{w.datei}: {w.feld} — {w.text}"
                          for w in pruefen.zitat_warnungen(buch, nicht_woertlich)]

        bewertet = bewerten.buch_bewerten(buch)
        kollision = _slug_kollision(bewertet)
        if kollision:
            fehler_gesamt.append(f"{name}: institution — {kollision}")
            continue

        gute.append((name, buch, bewertet))

    zusatz: list[dict] = []
    if seiten_ordner is not None:
        try:
            zusatz = lesen.zusatzseiten_lesen(seiten_ordner)
        except lesen.LeseFehler as e:
            fehler_gesamt.append(f"{seiten_ordner.name}/{e.datei}: kopf — {e.text}")

    sammel = [name for name, buch, _ in gute if buch["meta"].get("sammelbuch") is True]
    if len(sammel) > 1:
        fehler_gesamt.append(f"{', '.join(sammel)}: sammelbuch — höchstens ein Buch darf sammelbuch: true tragen")

    if fehler_gesamt:
        for z in fehler_gesamt:
            print(z, file=sys.stderr)
        print(f"{len(fehler_gesamt)} Fehler, nichts geschrieben.", file=sys.stderr)
        return 1

    _warnungen_zeigen(warnungen)
    gesamt_wetten = sum(len(bewertet["wetten"]) for _, _, bewertet in gute)
    plural = "n" if gesamt_wetten != 1 else ""
    buch_wort = "Buch" if len(gute) == 1 else "Bücher"

    if nur_pruefen:
        print(f"OK: {len(gute)} {buch_wort}, {gesamt_wetten} Wette{plural}, keine Fehler.")
        return 0

    build_zeit = datetime.now().strftime("%Y-%m-%d %H:%M")
    fuss_wurzel = [(z["titel"], f"{z['name']}/") for z in zusatz]
    fuss_buch = [(z["titel"], f"../{z['name']}/") for z in zusatz]
    uebersicht: list[dict] = []
    feed_eintraege: list[dict] = []
    for name, buch, bewertet in gute:
        seiten.seiten_schreiben(buch["meta"], bewertet, ausgabe / name, build_zeit,
                                url=f"{url}{name}/" if url else None, fuss_links=fuss_buch)
        wetten = bewertet["wetten"]
        feed_eintraege += feed.eintraege_aus(wetten, praefix=f"{name}/",
                                          sp=sprache.von_meta(buch["meta"]))
        aufgeloest = sum(1 for w in wetten if w["_bewertung"]["status"] == "aufgeloest")
        offen = sum(1 for w in wetten if w["_bewertung"]["status"] == "offen")
        institutionen = sorted({w["institution"] for w in wetten})
        uebersicht.append({
            "ordner": name,
            "titel": str(buch["meta"].get("titel", name)),
            "institutionen": institutionen,
            "wetten": len(wetten),
            "aufgeloest": aufgeloest,
            "offen": offen,
            # ersetzt (FORMAT.md §1.3.3), verfallen, strittig: zählt in "wetten", sonst nirgends
            "sonstige": len(wetten) - aufgeloest - offen,
        })

    seiten.uebersicht_schreiben(uebersicht, ausgabe, build_zeit, feed_eintraege=feed_eintraege, url=url,
                                fuss_links=fuss_wurzel)
    seiten.zusatzseiten_schreiben(zusatz, ausgabe, build_zeit, fuss_links=fuss_wurzel)
    zweig = _zweig(buecher_ordner)
    seiten.buecher_schreiben([_bucheintrag(name, buch["meta"], repo, zweig) for name, buch, _ in gute], ausgabe)
    if url:
        karte = [e for name, _, bewertet in gute
                 for e in sitemap.eintraege_buch(name, bewertet["wetten"], seiten.slug)]
        bekannt = {rel for rel, _ in karte}
        karte = sitemap.zusatz_eintraege(ausgabe, bekannt) + karte
        (ausgabe / "sitemap.xml").write_text(sitemap.sitemap_xml([(url + rel, lm) for rel, lm in karte]),
                                             encoding="utf-8")
    print(f"OK: {len(gute)} {buch_wort}, {gesamt_wetten} Wette{plural}, nach {ausgabe}")
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if any(a in ("-h", "--help", "--hilfe") for a in argv):
        print(HILFE)
        return 0
    nur_pruefen = "--pruefen" in argv
    argv = [a for a in argv if a != "--pruefen"]

    repo = None
    if "--repo" in argv:
        i = argv.index("--repo")
        repo = argv[i + 1] if i + 1 < len(argv) else None
        del argv[i:i + 2]

    url = None
    if "--url" in argv:
        i = argv.index("--url")
        url = argv[i + 1] if i + 1 < len(argv) else None
        del argv[i:i + 2]
        if url and not url.endswith("/"):
            url += "/"

    nicht_woertlich = None
    if "--zitate" in argv:
        i = argv.index("--zitate")
        if i + 1 >= len(argv):
            print(HILFE, file=sys.stderr)
            return 2
        try:
            nicht_woertlich = pruefen.wortlaut_offen_lesen(Path(argv[i + 1]))
        except OSError as e:
            print(f"--zitate: {e}", file=sys.stderr)
            return 2
        del argv[i:i + 2]

    seiten_ordner = None
    if "--seiten" in argv:
        i = argv.index("--seiten")
        seiten_ordner = Path(argv[i + 1]) if i + 1 < len(argv) else None
        del argv[i:i + 2]

    stadt = None
    if argv and argv[0] == "neu" and "--stadt" in argv:
        i = argv.index("--stadt")
        stadt = argv[i + 1] if i + 1 < len(argv) else None
        del argv[i:i + 2]

    # Übrig gebliebene Schalter nie als Ordnernamen nehmen (01.11.2026: Ordner "--help").
    unbekannt = [a for a in argv if a.startswith("-")]
    if unbekannt:
        print(f"Unbekannter Schalter: {', '.join(unbekannt)}", file=sys.stderr)
        print(HILFE, file=sys.stderr)
        return 2

    if argv and argv[0] == "neu":
        if len(argv) != 2:
            print(HILFE, file=sys.stderr)
            return 2
        return _neu(Path(argv[1]), stadt)

    if len(argv) != 3 or argv[0] not in ("bauen", "alle"):
        print(HILFE, file=sys.stderr)
        return 2

    ordner, ausgabe = Path(argv[1]), Path(argv[2])
    if argv[0] == "bauen":
        return _bauen(ordner, ausgabe, nur_pruefen, url, nicht_woertlich)
    return _alle(ordner, ausgabe, nur_pruefen, repo, url, seiten_ordner, nicht_woertlich)
