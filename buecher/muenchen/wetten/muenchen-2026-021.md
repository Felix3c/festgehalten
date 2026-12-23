---
id: muenchen-2026-021
institution: Landeshauptstadt München
gesagt_von: 'Rathaus Umschau 210/2026 „Open Source: München entwickelt Tool für deutsche Kommunen"'
gesagt_am: 2026-11-02
quelle: https://ru.muenchen.de/2026/210/Open-Source-Muenchen-entwickelt-Tool-fuer-deutsche-Kommunen-126832
zitat: "Mit der Produktivversion für alle Kommunen in Deutschland wird Anfang Dezember gerechnet."
frage: "Ist die Testphase des eNoVA-Editors bis zum 10.12.2026 beendet und eine Produktivversion für alle Kommunen freigegeben?"
typ: ja_nein
pruefung_am: 2026-12-11
prognosen:
  - von: Landeshauptstadt München
    wert: 0.80
    hinterlegt_am: 2026-11-02
    art: voraussichtlich
  - von: Computer
    wert: 0.70
    hinterlegt_am: 2026-11-02
    art: geschaetzt
ausgang: 0
aufgeloest_am: 2026-12-17
beleg_ausgang: https://github.com/it-at-m/eNoVa-Editor/commit/97246bc
vermerke:
  - am: 2026-11-02
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Auftrag Guard weiterbauen, Felix 03.10.2026; Regel Großstadt-Bücher 05.10./17.10.2026). Quelle am 02.11.2026 abgerufen, Zitat wörtlich; lokale Kopie recherche/belege/2026-11-02-ru-muenchen-210-enova-editor.html, SHA-256 3c5708878cfc5890139a6e0c06283e2cd34e2e4a9e434ed72bd199eab1f1a290. Archivkopie: keine (Frage 556 offen)."
  - am: 2026-12-17
    text: "Aufgelöst am 2026-12-17 (Claude für den Halter, Dauerlauf, Prüfrunde PT34): Nein. Die Projektseite enova-editor.oss.muenchen.de wird aus dem Ordner docs des Repos it-at-m/eNoVa-Editor veröffentlicht. Im Stand vom Prüftag (Commit 515c9c8 vom 11.12.2026) sagt docs/index.html weiter: »Das Projekt befindet sich derzeit in der Testphase. Diese wird voraussichtlich am 1. Dezember 2026 abgeschlossen.« Erst Commit 97246bc »Index-page updated (#185)« vom 14.12.2026 ersetzt den Satz durch »Der eNoVA-Editor ist als Produkt voll einsetzbar.«, also nach der Frist 10.12.2026. Die Ausgaben auf GitHub bis 10.12. (v1.1.1 am 27.11., v1.2.0 am 04.12.2026) nennen sich in ihren Notizen nicht Produktivversion; die Seite der Stadt (stadt.muenchen.de/news/enova-editor.html) sagt am 2026-12-17 weiter »für Anfang Dezember geplant«; eine Websuche fand keine Meldung der Stadt über die Freigabe. Grenze: Die Software war seit v1.0.0 nutzbar, die Wette fragt nach einer datierten Aussage bis 10.12., und die kam vier Tage zu spät. Die Quelle (Rathaus Umschau 210) enthält am 2026-12-17 das Zitat weiter wörtlich (SHA-256 unverändert 3c570887…). Der Halter hat lokale Kopien der am 2026-12-17 abgerufenen Seiten (nicht veröffentlicht): docs/index.html bei 515c9c8 SHA-256 45764168a2d1560e0858638caadd332a8992a0c1e1df38ab2282eae695b989ec, Commit 97246bc (API) SHA-256 2b2b3419ee86730dc9b6cda513962db35bb77d443a245e808c204053425085bd, Projektseite heute SHA-256 2892ea392d7342b934bd21c19785218ea65b5883fb8d9ff8ef53f1bbefec0c0d, Ausgabenliste SHA-256 c7bfd260f8e628ad5f8b076b5c6f8974ce8bdbdd1daa4d7cd6636493388343c4."
---

## Kontext
Ab Januar 2027 müssen Kommunen Vorkaufsrechtsanfragen von Notaren digital bearbeiten (eNoVA-Gesetz, BGBl. I 2026, Nr. 192). Das IT-Referat baut dafür seit August den quelloffenen eNoVA-Editor für alle Kommunen, seit Mitte Oktober läuft die Testphase. Die Projektseite enova-editor.oss.muenchen.de nannte am 02.11.2026 das Testende „voraussichtlich am 1. Dezember 2026“. Gesagt: 02.11.2026.

Wichtig für die Prüfung: Auf GitHub (it-at-m/eNoVa-Editor) gibt es schon seit dem 27.10.2026 eine Ausgabe mit der Nummer v1.0.0, während die Projektseite weiter „Testphase“ sagt. Diese Ausgabe allein zählt deshalb nicht als Produktivversion.

## Übersetzung
„wird … gerechnet“ ist ein Vorbehalt → `voraussichtlich`, 0,80. „Anfang Dezember“ heißt bis 10.12.2026, wie bei „Anfang November“ in bremen-2026-002 (Lesart des Halters). Ja, wenn die Stadt, die Projektseite oder eine Ausgabe auf GitHub bis dahin datiert sagt, dass die Testphase beendet ist oder eine Version die Produktivversion ist. Nein, wenn die Projektseite am Prüftag weiter „Testphase“ sagt und keine solche Aussage bis zum 10.12.2026 vorliegt. `pruefung_am` ist der Folgetag.

## Begründung Computer
Dafür: Die Software ist öffentlich und läuft, das Testende hat ein festes Datum, und das Gesetz greift am 01.01.2027, ein Rutschen hilft also keinem. Dagegen: Nur neun Tage Puffer nach dem Testende, Rückmeldungen vieler Kommunen können kurz vor Schluss Fehler bringen, und ein stiller Übergang ohne klare Aussage ließe die Wette offen. Rund 0,70. Hinterlegt am 02.11.2026, vor `pruefung_am`.
