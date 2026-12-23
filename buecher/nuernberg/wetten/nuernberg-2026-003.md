---
id: nuernberg-2026-003
institution: Stadt Nürnberg
gesagt_von: "Stadt Nürnberg, Nachrichten aus dem Rathaus „Neuer Hauptstandort: Zentrale des Jugendamts zieht ins Stadthaus Q“ (Jugendamt)"
gesagt_am: 2026-10-08
quelle: https://www.nuernberg.de/presse/mitteilungen/pm_28255.html
zitat: "Anfang November 2026 zieht die Zentrale des Amts für Kinder, Jugendliche und Familien – Jugendamt der Stadt Nürnberg mit zahlreichen Leistungs- und Verwaltungsbereichen als erste Dienststelle in das neue Verwaltungsgebäude Stadthaus Q im ehemaligen Quelle-Versandzentrum."
frage: "Ist die Zentrale des Nürnberger Jugendamts bis zum Mittwoch, 11.11.2026 ins Stadthaus Q (Adam-Klein-Straße 181a) umgezogen und dort für Bürgerinnen und Bürger geöffnet?"
typ: ja_nein
pruefung_am: 2026-11-12
prognosen:
  - von: Stadt Nürnberg
    wert: 1.00
    hinterlegt_am: 2026-10-08
    art: angekuendigt
  - von: Computer
    wert: 0.85
    hinterlegt_am: 2026-10-24
    art: geschaetzt
ausgang: 1
aufgeloest_am: 2026-11-13
beleg_ausgang: https://www.nuernberg.de/internet/jugendamt/aktuell_100407.html
vermerke:
  - am: 2026-10-24
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard Nürnberg-Buch; Regel Großstadt-Bücher Felix 05.10./17.10.2026); Quelle gelesen und am 24.10.2026 (~05:20 MESZ) abgerufen, Zitat wörtlich gegen den Text geprüft."
  - am: 2026-10-24
    text: "Archiv: https://web.archive.org/web/20261008131656/https://www.nuernberg.de/presse/mitteilungen/pm_28255.html (am 24.10.2026 geprüft, die Kopie enthält das Zitat wörtlich). Der Halter hat eine lokale Kopie der am 24.10.2026 abgerufenen Quelle (nur privat, nicht veröffentlicht), SHA-256 5781e1cddd7d9c995e7ebbb8d11dfaa1b3ee1bcd3fc1f8b44205b6512075e2b5."
  - am: 2026-11-13
    text: "Aufgelöst durch Claude für den Halter (Dauerlauf, Guard Prüftag PT17, 13.11.2026): Ja. Beleg: Seite des Jugendamts „Neuer Standort des Jugendamts im Stadthaus Q“ (https://www.nuernberg.de/internet/jugendamt/aktuell_100407.html, am 13.11.2026 über holen.py abgerufen, SHA-256 e7afe78e73957f1fbb8d54feae57f9ffcc42f8781d3d2a8e81e5b2b51a52871f): „Das Jugendamt Nürnberg ist mit seiner Zentrale und weiteren Dienststellen in das Stadthaus Q im ehemaligen Quelle-Versandzentrum umgezogen.“ und „Seit Mittwoch, 11. November 2026, sind wir am neuen Standort für Sie da.“ Betroffen laut Seite unter anderem der Hauptstandort Dietzstraße 4 mit Jugendamtsleitung. Die Startseite des Amts (https://www.nuernberg.de/internet/jugendamt/, SHA-256 8aaf2fd2…) sagt dasselbe; ihr Kontaktkasten nennt noch die Dietzstraße 4 (nicht nachgezogen, ändert den Ausgang nicht). Eine eigene Pressemitteilung zum Umzug gab es bis 13.11. nicht (press_release_new.json, 4.000 Meldungen, am 13.11.2026 durchsucht)."
---

## Kontext
Das Stadthaus Q im ehemaligen Quelle-Versandzentrum an der Fürther Straße soll schrittweise rund 1.500 Beschäftigte der Stadtverwaltung aufnehmen; das Jugendamt ist die erste Dienststelle. Die bisherigen Standorte, auch die Dietzstraße 4, schließen laut Meldung vom 05. bis 10.11. für Publikum. Dieselbe Meldung sagt: „Ab Mittwoch, 11. November 2026, sind die betroffenen Abteilungen in der Adam-Klein-Straße 181a erreichbar.“ Gesagt: 08.10.2026; wer: Stadt Nürnberg (Jugendamt, Nachrichten aus dem Rathaus).

## Übersetzung
„zieht“ ohne Vorbehalt → `angekuendigt`, 1,00. „Anfang November“ wird hier mit dem Datum aus derselben Meldung gelesen: bis Mittwoch, 11.11.2026. Ja, wenn das Jugendamt bis dahin im Stadthaus Q für Publikum geöffnet hat (Meldung, Webseite des Amts, datiertes Foto). Ein Umzug nur einzelner Teile zählt, wenn die Stadt ihn als Umzug der Zentrale meldet. `pruefung_am` ist der Folgetag.

## Begründung Computer
Ein Umzug mit festen Schließtagen und neuer Postanschrift ist weit geplant, das Gebäude ist fertig. Kleine Verzögerungen gibt es bei Umzügen oft, aber selten um Wochen. Rund 0,85. Hinterlegt am 24.10.2026, vor `pruefung_am`.
