"""Fingerabdruck + OpenTimestamps-Stempel für Stadtbücher ohne Erlaubnis (Frage 728, Felix 20.11.2026: ja).

    python -I werkzeuge/zeitstempel.py <zweig> <stadt> [<zweig> <stadt> …]

Für jede Wettdatei `buecher/<stadt>/wetten/*.md` auf dem lokalen Zweig wird der SHA-256 über die Datei
gebildet, wie Git sie speichert (`git show`), nicht über die Arbeitskopie. So passt er später genau zur
Datei auf GitHub. Ins Repo kommt nur:

    zeitstempel/<stadt>/FINGERABDRUECKE.txt   Wette, SHA-256, Zweig-Commit, Zeit (kein Text, kein Zitat)
    zeitstempel/<stadt>/<wette>.md.ots        OpenTimestamps-Beleg

An die Kalender-Server geht nur eine Merkle-Wurzel mit Zufallszusatz (wie `~/belegt/ots_stempel.py`).
Prüfen kann jeder: `ots verify zeitstempel/<stadt>/<wette>.md.ots -f <wette>.md`, sobald die Wette online ist.
Bestätigung im Bitcoin-Block nachziehen (nach einigen Stunden): `python -I ~/belegt/ots_stempel.py upgrade <datei.ots>`.
"""
from __future__ import annotations

import hashlib
import io
import os
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ZIEL = Path("zeitstempel")
KALENDER = [
    "https://a.pool.opentimestamps.org",
    "https://b.pool.opentimestamps.org",
    "https://a.pool.eternitywall.com",
    "https://ots.btc.catallaxy.com",
]
MINDESTENS = 2  # wie der offizielle Client
UA = "zeitstempel/1.0"


@dataclass(frozen=True)
class Fingerabdruck:
    wette: str
    pfad: str
    sha256: str
    inhalt: bytes


def _git(repo: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True).stdout


def fingerabdruecke(repo: Path, zweig: str, stadt: str) -> list[Fingerabdruck]:
    ordner = f"buecher/{stadt}/wetten/"
    namen = _git(repo, "ls-tree", "-r", "--name-only", zweig, "--", ordner).decode().split()
    ergebnis = []
    for pfad in sorted(n for n in namen if n.endswith(".md")):
        inhalt = _git(repo, "show", f"{zweig}:{pfad}")
        ergebnis.append(Fingerabdruck(Path(pfad).stem, pfad, hashlib.sha256(inhalt).hexdigest(), inhalt))
    return ergebnis


def ots_pfad(stadt: str, wette: str) -> Path:
    return ZIEL / stadt / f"{wette}.md.ots"


def liste_text(stadt: str, commit: str, zeit: str, fa: list[Fingerabdruck]) -> str:
    kopf = [
        f"# Fingerabdrücke {stadt} (Frage 728: nur Prüfsumme + Zeitstempel, kein Text)",
        f"# Zweig-Commit {commit}, gestempelt {zeit}, SHA-256 über die Datei wie im Repo gespeichert",
        "# wette  sha256",
    ]
    return "\n".join(kopf + [f"{f.wette}  {f.sha256}" for f in fa]) + "\n"


def _stempeln(fa: list[Fingerabdruck]):
    from opentimestamps.calendar import RemoteCalendar
    from opentimestamps.core.op import OpAppend, OpSHA256
    from opentimestamps.core.timestamp import DetachedTimestampFile, make_merkle_tree

    stempel, wurzeln = [], []
    for f in fa:
        ts = DetachedTimestampFile.from_fd(OpSHA256(), io.BytesIO(f.inhalt))
        wurzeln.append(ts.timestamp.ops.add(OpAppend(os.urandom(16))).ops.add(OpSHA256()))
        stempel.append(ts)
    spitze = make_merkle_tree(wurzeln)
    antworten = 0
    for url in KALENDER:
        try:
            spitze.merge(RemoteCalendar(url, user_agent=UA).submit(spitze.msg, timeout=20))
            antworten += 1
        except Exception as e:  # ein ausgefallener Kalender ist kein Abbruch, solange zwei antworten
            print(f"Kalender {url}: {e}", file=sys.stderr)
    if antworten < MINDESTENS:
        raise SystemExit(f"nur {antworten} Kalender-Antwort(en), mindestens {MINDESTENS}; nichts geschrieben")
    return stempel, antworten


def stempeln(repo: Path, zweig: str, stadt: str) -> int:
    from opentimestamps.core.serialize import StreamSerializationContext

    fa = fingerabdruecke(repo, zweig, stadt)
    if not fa:
        raise SystemExit(f"{zweig}: keine Wettdateien unter buecher/{stadt}/wetten/")
    stempel, antworten = _stempeln(fa)
    ordner = repo / ZIEL / stadt
    ordner.mkdir(parents=True, exist_ok=True)
    for f, ts in zip(fa, stempel):
        ziel = repo / ots_pfad(stadt, f.wette)
        tmp = ziel.with_suffix(".ots.neu")
        with open(tmp, "wb") as out:
            ts.serialize(StreamSerializationContext(out))
        os.replace(tmp, ziel)
    commit = _git(repo, "rev-parse", "--short", zweig).decode().strip()
    zeit = datetime.now().astimezone().strftime("%Y-%m-%dT%H:%M%z")
    liste = ordner / "FINGERABDRUECKE.txt"
    tmp = liste.with_suffix(".txt.neu")
    tmp.write_text(liste_text(stadt, commit, zeit, fa), encoding="utf-8", newline="\n")
    os.replace(tmp, liste)
    print(f"{stadt}: {len(fa)} Wetten gestempelt, {antworten} Kalender, Zweig {commit}")
    return len(fa)


def main(argv: list[str]) -> int:
    if len(argv) < 2 or len(argv) % 2:
        print(__doc__)
        return 2
    for zweig, stadt in zip(argv[::2], argv[1::2]):
        stempeln(REPO, zweig, stadt)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
