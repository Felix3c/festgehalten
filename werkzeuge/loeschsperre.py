"""Löschsperre: öffentliche Wetten werden nie still gelöscht (GU-RZ, Felix 761, 20.11.2026).

Anlass: essen-2025-013 (Grundschule Moltkestraße) stand sieben Wochen öffentlich und wurde am 10.10.2026
nach „verwerfen“ (Frage 224) ganz gelöscht; wer sie suchte, fand nichts. Ab jetzt bleibt eine Wette stehen
und bekommt im Kopf `zurueckgezogen: {am, grund}` (FORMAT.md §1.3.6). Die Seite zeigt dann
„von uns zurückgezogen am …, weil …“.

Eine Wette ist eine Datei `buecher/<buch>/wetten/**/<id>.md`. Verschieben innerhalb des Repos ist erlaubt
(die id bleibt), Löschen nicht.

Aufrufe:
  python werkzeuge/loeschsperre.py                    # vergleicht mit origin/master (was öffentlich ist)
  python werkzeuge/loeschsperre.py --gegen <ref>      # vergleicht mit einem anderen Stand
  python werkzeuge/loeschsperre.py --staged           # pre-commit-Hook: Löschen im Index ablehnen
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path, PurePosixPath

REPO = Path(__file__).resolve().parent.parent


def ist_wettdatei(pfad: str) -> bool:
    teile = PurePosixPath(pfad).parts
    return (len(teile) >= 4 and teile[0] == "buecher" and teile[2] == "wetten"
            and pfad.endswith(".md") and "docs" not in teile)


def _ids(pfade: list[str]) -> set[str]:
    return {PurePosixPath(p).stem for p in pfade if ist_wettdatei(p)}


def geloeschte_ids(vorher: list[str], jetzt: list[str]) -> list[str]:
    """ids, die vorher als Wettdatei da waren und jetzt nirgends mehr (Verschieben zählt nicht)."""
    return sorted(_ids(vorher) - _ids(jetzt))


def _git(repo: Path, *args: str) -> list[str]:
    aus = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return [z for z in aus.splitlines() if z]


def staged_geloescht(repo: Path) -> list[str]:
    """Wetten, deren Datei der nächste Commit entfernt, ohne dass die id anderswo im Index bleibt."""
    vorher = _git(repo, "ls-tree", "-r", "--name-only", "HEAD", "--", "buecher")
    jetzt = _git(repo, "ls-files", "--cached", "--", "buecher")
    return geloeschte_ids(vorher, jetzt)


def gegen_ref(repo: Path, ref: str) -> list[str]:
    vorher = _git(repo, "ls-tree", "-r", "--name-only", ref, "--", "buecher")
    jetzt = _git(repo, "ls-files", "--cached", "--", "buecher")
    return geloeschte_ids(vorher, jetzt)


def main(argv: list[str]) -> int:
    if "--staged" in argv:
        repo = Path.cwd()  # Hook läuft auch in Buch-Zweigen (eigene Arbeitsordner)
        try:
            treffer = staged_geloescht(repo)
        except subprocess.CalledProcessError:
            return 0  # erster Commit ohne HEAD: nichts zu vergleichen
        grund = "würden mit diesem Commit gelöscht"
    else:
        ref = argv[argv.index("--gegen") + 1] if "--gegen" in argv else "origin/master"
        treffer = gegen_ref(REPO, ref)
        grund = f"stehen in {ref}, fehlen hier"
    if not treffer:
        return 0
    print(f"Löschsperre (Frage 761): {len(treffer)} Wette(n) {grund}:", file=sys.stderr)
    for wid in treffer:
        print(f"  {wid}", file=sys.stderr)
    print("Nicht löschen: Datei behalten und im Kopf `zurueckgezogen: {am, grund}` setzen (FORMAT.md §1.3.6).",
          file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
