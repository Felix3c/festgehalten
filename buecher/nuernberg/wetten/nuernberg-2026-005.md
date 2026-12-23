---
id: nuernberg-2026-005
institution: Stadt Nürnberg
gesagt_von: "Stadt Nürnberg, Nachrichten aus dem Rathaus „Kanalbauarbeiten verbessern Abwasserableitung in Wöhrd“ (Stadtentwässerung und Umweltanalytik Nürnberg, Sun)"
gesagt_am: 2026-07-24
quelle: https://www.nuernberg.de/presse/mitteilungen/pm_27893.html
zitat: "Juli 2026, bis voraussichtlich Ende November für den Durchgangsverkehr gesperrt."
frage: "Ist die Wöhrder Hauptstraße in Nürnberg bis zum Montag, 30.11.2026 wieder für den Durchgangsverkehr frei (Ende der Kanalbauarbeiten der Sun)?"
typ: ja_nein
pruefung_am: 2026-12-01
prognosen:
  - von: Stadt Nürnberg
    wert: 0.80
    hinterlegt_am: 2026-07-24
    art: voraussichtlich
  - von: Computer
    wert: 0.60
    hinterlegt_am: 2026-10-24
    art: geschaetzt
ausgang: 0
aufgeloest_am: 2026-12-17
beleg_ausgang: https://www.nuernberg.de/internet/soer_nbg/aeussere_cramerklettstrasse.html
vermerke:
  - am: 2026-10-24
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard Nürnberg-Buch; Regel Großstadt-Bücher Felix 05.10./17.10.2026); Quelle gelesen und am 24.10.2026 (~05:20 MESZ) abgerufen, Zitat wörtlich gegen den Text geprüft."
  - am: 2026-10-24
    text: "Archiv: https://web.archive.org/web/20260726070100/https://www.nuernberg.de/presse/mitteilungen/pm_27893.html (am 24.10.2026 geprüft, die Kopie enthält das Zitat wörtlich). Der Halter hat eine lokale Kopie der am 24.10.2026 abgerufenen Quelle (nur privat, nicht veröffentlicht), SHA-256 132896613dd8cbfc089cde2f48cfaf8449a77ccb95072104e9f8b89553c890ba."
  - am: 2026-12-17
    text: "Aufgelöst am 17.12.2026 (Claude für den Halter, Dauerlauf, Prüfrunde PT34): Nein, zwei bis drei Tage später. Servicebetrieb Öffentlicher Raum (SÖR), Projektseite „Umbau Kreuzung Äußere Cramer-Klett-Straße / Wöhrder Hauptstraße abgeschlossen“ (https://www.nuernberg.de/internet/soer_nbg/aeussere_cramerklettstrasse.html, abgerufen 17.12.2026 über holen.py, SHA-256 2d1d5dfa646c81db0856c3ce201d3a3f3a3763051d7f5664dc76b86c8c5d0577; Archiv https://web.archive.org/web/20261217083624/https://www.nuernberg.de/internet/soer_nbg/aeussere_cramerklettstrasse.html): „Freigabe für den Verkehr am 2. Dezember 2026“, „Am Mittwoch, 2. Dezember 2026, wurde um 9 Uhr eine neue Ampelanlage in Betrieb genommen. Im Anschluss wurden die Baustellenabsperrungen entfernt und die Kreuzung wurde wieder für den Verkehr freigegeben. Ab Donnerstag, 3. Dezember, fahren auch die Busse der VAG … wieder nach dem regulären Fahrplan.“ Die Kreuzung liegt am Ende der Wöhrder Hauptstraße und gehört laut Ausgangsmeldung zu denselben Arbeiten („auch diese Arbeiten“ Ende November); bis 02.12. war dort kein Durchgangsverkehr möglich, und die Busse der VAG (laut Ausgangsmeldung Linien 36 und 94 umgeleitet) fuhren erst ab 03.12. wieder regulär. Die Kanalbaustellen-Seite der Sun nennt am 17.12.2026 unverändert „Sperrung der Wöhrder Hauptstraße von 30. Juli 2026 bis Ende November 2026“ ohne Fertigmeldung (SHA-256 6843610ad275d33d633ed2c49e229285f3087bf571877e33ab4a9efce48cf6c1). Ungeklärt: ob die Kanalbau-Sperrung im Straßenzug selbst schon vor dem 30.11. endete; für den Durchgangsverkehr zählt die gesperrte Kreuzung. Teilerfüllung ist Nein (FORMAT §2.2). Lokale Kopien in wettbuch-notizen/pt34-2026-12-17-zj/."
---

## Kontext
Im Stadtteil Wöhrd staut sich Abwasser in der Herrnstraße zurück. Die Stadtentwässerung (Sun, städtischer Eigenbetrieb) baut zwei Schächte um und einen neu, damit das Abwasser in den Pegnitztalsammler fließt. Gleichzeitig erneuert Sör die Ampel an der Äußeren Cramer-Klett-Straße und saniert die Straße; laut Meldung sollen „auch diese Arbeiten“ Ende November 2026 fertig sein. Die Buslinien 36 und 94 fahren Umleitung. Gesagt: 24.07.2026; wer: Stadt Nürnberg (Stadtentwässerung und Umweltanalytik Nürnberg, Sun, Nachrichten aus dem Rathaus).

## Übersetzung
„bis voraussichtlich“ → `voraussichtlich`, 0,80. „Ende November“ heißt bis 30.11.2026. Ja, wenn die Sperrung bis dahin aufgehoben ist (Meldung der Stadt, VAG-Fahrplan ohne Umleitung, datiertes Foto). `pruefung_am` ist der Folgetag.

## Begründung Computer
Kanalbau mit Nachtarbeit an wenigen Schächten ist gut planbar, die Frist hat vier Monate. Untergrund und Abwasserstände können aber aufhalten. Rund 0,60. Hinterlegt am 24.10.2026, vor `pruefung_am`.
