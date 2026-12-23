"""Rohkopien: Sperre gegen Kopien fremder Seiten im öffentlichen Repo.

Anlass (19.11.2026, Verbesserer Guard): Seit 02.11. kamen 103 Kopien fremder Seiten (Stadtseiten, Radio Bonn,
Anthropic, Amazon …) in lokale Commits unter `recherche/belege/`, obwohl sie lokal bleiben sollten.
Beschluss Felix 20.11.2026 (Frage 766): herausnehmen, in der Wette nur Link + SHA-256, Sperre gegen neue.

Regel: Im Repo stehen nur die Kopien aus `recherche/belege-oeffentlich.txt` (Stand GitHub 02.11.2026).
Neue Kopien bleiben als Datei auf dem Laptop (gleicher Pfad, `.gitignore` hält sie draußen); die Wette
nennt Pfad und SHA-256, damit jeder mit der eigenen Kopie nachrechnen kann.

Aufrufe:
  python werkzeuge/rohkopien.py            # prüft den Stand im Repo, Rückgabe 1 bei neuen Kopien
  python werkzeuge/rohkopien.py --staged   # für den pre-commit-Hook: neue Kopien im Index ablehnen
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PRAEFIX = "recherche/belege/"


def erlaubte_lesen(pfad: Path) -> set[str]:
    zeilen = (z.strip() for z in pfad.read_text(encoding="utf-8").splitlines())
    return {z for z in zeilen if z and not z.startswith("#")}


def neue_rohkopien(getrackt: list[str], erlaubt: set[str]) -> list[str]:
    return sorted(p for p in getrackt if p.startswith(PRAEFIX) and p not in erlaubt)


def _git(repo: Path, *args: str) -> list[str]:
    aus = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return [z for z in aus.splitlines() if z]


def staged_neu(repo: Path) -> list[str]:
    """Neu hinzugefügte Dateien unter recherche/belege/ im Index (vor dem Commit)."""
    return sorted(p for p in _git(repo, "diff", "--cached", "--name-only", "--diff-filter=A")
                  if p.startswith(PRAEFIX))


def main(argv: list[str]) -> int:
    if "--staged" in argv:
        treffer = staged_neu(Path.cwd())  # Hook läuft auch in Buch-Zweigen (eigene Arbeitsordner)
        grund = "neu im Commit"
    else:
        treffer = neue_rohkopien(_git(REPO, "ls-files", PRAEFIX),
                                 erlaubte_lesen(REPO / "recherche" / "belege-oeffentlich.txt"))
        grund = "im Repo, aber nicht in recherche/belege-oeffentlich.txt"
    if not treffer:
        return 0
    print(f"Sperre Rohkopien (Frage 766): {len(treffer)} Kopie(n) fremder Seiten {grund}:", file=sys.stderr)
    for p in treffer:
        print(f"  {p}", file=sys.stderr)
    print("Kopie lokal lassen (git rm --cached <datei>), in der Wette nur Link + SHA-256 nennen.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
