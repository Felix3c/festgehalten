"""Tests für loeschsperre.py (GU-RZ, Felix 761, 20.11.2026): öffentliche Wetten nie still löschen."""
import subprocess
from pathlib import Path

from loeschsperre import geloeschte_ids, ist_wettdatei, staged_geloescht


def test_wettdatei_erkannt():
    assert ist_wettdatei("buecher/essen/wetten/essen-2025-013.md")
    assert not ist_wettdatei("buecher/essen/BUCH.md")
    assert not ist_wettdatei("buecher/essen/docs/notiz.md")
    assert not ist_wettdatei("recherche/essen.md")
    assert not ist_wettdatei("buecher/essen/PERSONEN.yaml")


def test_geloescht_ist_was_vorher_da_war_und_jetzt_fehlt():
    vorher = ["buecher/a/wetten/a-1.md", "buecher/a/wetten/a-2.md", "buecher/a/BUCH.md"]
    jetzt = ["buecher/a/wetten/a-1.md", "buecher/a/BUCH.md"]
    assert geloeschte_ids(vorher, jetzt) == ["a-2"]


def test_verschieben_ist_kein_loeschen():
    vorher = ["buecher/a/wetten/a-1.md"]
    jetzt = ["buecher/a/wetten/2025/a-1.md"]
    assert geloeschte_ids(vorher, jetzt) == []


def _git(repo: Path, *a: str) -> None:
    subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@t", *a],
                   check=True, capture_output=True)


def test_staged_geloescht_findet_geloeschte_wette(tmp_path: Path):
    _git(tmp_path, "init", "-q")
    w = tmp_path / "buecher" / "a" / "wetten"
    w.mkdir(parents=True)
    (w / "a-1.md").write_text("x", encoding="utf-8")
    (w / "a-2.md").write_text("y", encoding="utf-8")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-qm", "start")
    _git(tmp_path, "rm", "-q", "buecher/a/wetten/a-2.md")
    assert staged_geloescht(tmp_path) == ["a-2"]


def test_staged_verschieben_ist_erlaubt(tmp_path: Path):
    _git(tmp_path, "init", "-q")
    w = tmp_path / "buecher" / "a" / "wetten"
    w.mkdir(parents=True)
    (w / "a-1.md").write_text("x", encoding="utf-8")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-qm", "start")
    (w / "alt").mkdir()
    _git(tmp_path, "mv", "buecher/a/wetten/a-1.md", "buecher/a/wetten/alt/a-1.md")
    assert staged_geloescht(tmp_path) == []
