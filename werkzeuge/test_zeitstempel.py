"""Tests für zeitstempel.py (pytest werkzeuge/test_zeitstempel.py).

Frage 728 (Felix 20.11.2026: ja): Für Stadtbücher ohne Erlaubnis der Stadt geht nur der
Fingerabdruck (SHA-256) jeder Wettdatei mit OpenTimestamps-Stempel online, kein Text, kein Zitat.
"""
import hashlib
import subprocess

import pytest

from zeitstempel import fingerabdruecke, liste_text, ots_pfad


@pytest.fixture
def repo(tmp_path):
    def git(*a):
        subprocess.run(["git", "-C", str(tmp_path), *a], check=True, capture_output=True)

    git("init", "-q", "-b", "buch-x")
    git("config", "user.email", "t@t")
    git("config", "user.name", "t")
    git("config", "core.autocrlf", "false")
    w = tmp_path / "buecher" / "xstadt" / "wetten"
    w.mkdir(parents=True)
    (w / "xstadt-2026-001.md").write_bytes(b"eins\n")
    (w / "xstadt-2026-002.md").write_bytes(b"zwei\n")
    (tmp_path / "buecher" / "xstadt" / "BUCH.md").write_bytes(b"buch\n")
    git("add", ".")
    git("commit", "-q", "-m", "x")
    return tmp_path


def test_fingerabdruck_ueber_den_git_stand(repo):
    fa = fingerabdruecke(repo, "buch-x", "xstadt")
    assert [f.wette for f in fa] == ["xstadt-2026-001", "xstadt-2026-002"]
    assert fa[0].sha256 == hashlib.sha256(b"eins\n").hexdigest()
    assert fa[0].inhalt == b"eins\n"


def test_nur_wettdateien_nicht_das_buch(repo):
    assert all("BUCH" not in f.pfad for f in fingerabdruecke(repo, "buch-x", "xstadt"))


def test_arbeitskopie_zaehlt_nicht(repo):
    (repo / "buecher" / "xstadt" / "wetten" / "xstadt-2026-001.md").write_bytes(b"geaendert\n")
    fa = fingerabdruecke(repo, "buch-x", "xstadt")
    assert fa[0].sha256 == hashlib.sha256(b"eins\n").hexdigest()


def test_liste_enthaelt_keinen_text(repo):
    fa = fingerabdruecke(repo, "buch-x", "xstadt")
    text = liste_text("xstadt", "abc1234", "2026-11-20T19:40+0100", fa)
    assert "eins" not in text and "zwei" not in text
    assert hashlib.sha256(b"zwei\n").hexdigest() in text
    assert "abc1234" in text


def test_ots_pfad():
    assert ots_pfad("xstadt", "xstadt-2026-001").as_posix() == "zeitstempel/xstadt/xstadt-2026-001.md.ots"


def test_unbekannter_zweig_bricht_ab(repo):
    with pytest.raises(subprocess.CalledProcessError):
        fingerabdruecke(repo, "gibtsnicht", "xstadt")
