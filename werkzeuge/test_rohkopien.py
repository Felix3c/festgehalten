"""Tests für rohkopien.py (pytest werkzeuge/test_rohkopien.py).

Sperre gegen Kopien fremder Seiten im Repo (Beschluss Felix 20.11.2026, Frage 766): Im Repo stehen nur
die Kopien, die vor dem 02.11.2026 schon öffentlich waren (Liste `recherche/belege-oeffentlich.txt`).
Neue Kopien bleiben auf dem Laptop, die Wette nennt nur Link + SHA-256.
"""
import subprocess
from pathlib import Path

import pytest

from rohkopien import REPO, erlaubte_lesen, neue_rohkopien, staged_neu

LISTE = REPO / "recherche" / "belege-oeffentlich.txt"


def test_bekannte_kopie_ist_erlaubt():
    assert neue_rohkopien(["recherche/belege/a.html"], {"recherche/belege/a.html"}) == []


def test_unbekannte_kopie_wird_gemeldet():
    getrackt = ["recherche/belege/a.html", "recherche/belege/b.html"]
    assert neue_rohkopien(getrackt, {"recherche/belege/a.html"}) == ["recherche/belege/b.html"]


def test_dateien_ausserhalb_der_belege_zaehlen_nicht():
    assert neue_rohkopien(["buecher/koeln/wetten/x.md", "recherche/belege-oeffentlich.txt"], set()) == []


def test_liste_ignoriert_kommentare_und_leerzeilen(tmp_path):
    p = tmp_path / "l.txt"
    p.write_text("# Kommentar\n\nrecherche/belege/a.html\n  recherche/belege/b.json  \n", encoding="utf-8")
    assert erlaubte_lesen(p) == {"recherche/belege/a.html", "recherche/belege/b.json"}


def test_staged_neu_findet_neue_kopie_im_index(tmp_path):
    def git(*a):
        subprocess.run(["git", "-C", str(tmp_path), *a], check=True, capture_output=True)
    git("init", "-q")
    (tmp_path / "recherche" / "belege").mkdir(parents=True)
    (tmp_path / "recherche" / "belege" / "neu.html").write_text("x", encoding="utf-8")
    (tmp_path / "andere.md").write_text("y", encoding="utf-8")
    git("add", "-f", ".")
    assert staged_neu(tmp_path) == ["recherche/belege/neu.html"]


@pytest.mark.skipif(not (REPO / ".git").exists(), reason="nur im echten Repo")
def test_im_repo_liegen_keine_neuen_kopien():
    getrackt = subprocess.run(["git", "-C", str(REPO), "ls-files", "recherche/belege"],
                              capture_output=True, text=True, check=True).stdout.split()
    assert neue_rohkopien(getrackt, erlaubte_lesen(LISTE)) == []


def test_gitignore_haelt_neue_kopien_draussen():
    zeilen = (REPO / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert "recherche/belege/" in [z.strip() for z in zeilen]
