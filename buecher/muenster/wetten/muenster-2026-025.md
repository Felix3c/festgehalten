---
id: muenster-2026-025
institution: Stadt Münster
gesagt_von: 'Stadtbücherei Münster, Mitteilungstext der Stadt (Pressemitteilung „Stadtteilbücherei am Hansaplatz vorübergehend geschlossen")'
gesagt_am: 2026-11-12
quelle: https://pressemitteilungen.stadt-muenster.de/api/item/1231765
zitat: "Ab Montag, 7. Dezember, ist die Stadtteilbücherei am Hansaplatz voraussichtlich wieder wie gewohnt geöffnet."
frage: Ist die Stadtteilbücherei am Hansaplatz ab Montag, 07.12.2026, wieder geöffnet?
typ: ja_nein
pruefung_am: 2026-12-08
prognosen:
  - von: Stadt Münster
    wert: 0.80
    hinterlegt_am: 2026-11-12
    art: voraussichtlich
  - von: Computer
    wert: 0.85
    hinterlegt_am: 2026-11-12
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-12
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Auftrag Guard weiterbauen, Felix 03.10.2026; Münster sechster Durchgang); Quelle abgerufen 12.11.2026."
  - am: 2026-11-12
    text: "Quelle ist die Schnittstelle des Presseportals der Stadt (Feld plain_article); Leseansicht derselben Mitteilung: https://www.stadt-muenster.de/aktuelles/pressemitteilungen#/item/1231765."
  - am: 2026-11-12
    text: "Lokale Kopie der Quelle: recherche/belege/2026-11-12-muenster-item-1231765.json, SHA-256 95a2f111902ebe60c190677d53b6cfcfc9f73e400087edcc743c8ff1b0ecc642. Archivkopie noch offen."
  - am: 2026-12-17
    text: "Nachprüfung 17.12.2026 (Claude für den Halter, Dauerlauf, Prüfrunde PT34): bleibt offen, Belege zeigen auf Ja. (1) Die Büchereiseite Hansaplatz (https://www.stadt-muenster.de/buecherei/orte-und-oeffnungszeiten/hansaplatz) trägt am 17.12. keinen Schließhinweis mehr, nur „Die Stadtteilbücherei am Hansaplatz legt vom 24. Dezember bis 3. Januar eine Weihnachtspause ein.“ Wayback: https://web.archive.org/web/20261217124235/https://www.stadt-muenster.de/buecherei/orte-und-oeffnungszeiten/hansaplatz (zurückgelesen, Satz drin). (2) Die Büchereimeldung „Weihnachten und Jahreswechsel“ vom 10.12.2026 nennt „Hansaplatz: 24. Dezember 2026 bis 3. Januar 2027“ als Weihnachtspause, also war die Bücherei zu diesem Zeitpunkt nicht mehr wegen der Renovierung zu. Wayback: https://web.archive.org/web/20261217124259/https://www.stadt-muenster.de/buecherei/aktuelles/newsdetail/oeffnungszeiten-weihnachten-und-jahreswechsel (zurückgelesen). (3) Im Presseportal der Stadt (alle Mitteilungen 03.11.–11.12.2026 durchgesehen) gibt es nach der Schließmeldung vom 12.11. keine Verlängerung. Grenze: Keine Quelle sagt ausdrücklich, dass am 07.12. geöffnet war; eine Suchmaschine zeigte eine Büchereimeldung „Renovierung der Stadtteilbücherei am Hansaplatz“ mit „öffnet wieder ab dem 7. Dezember“, die Seite liefert am 17.12. aber 404 und hat keine Archivkopie, Jahr ungeklärt. Nächster Schritt: Halter fragt die Bücherei (Hansaplatz) oder findet einen Bericht der Westfälischen Nachrichten vom 07./08.12. Lokale Kopien beim Halter (nicht veröffentlicht): Büchereiseite SHA-256 243af5408a2f359f6cf0eb5c9acc38ce5fbf3941899fa1c9337e628347dff7a5, Meldung Weihnachten 8450938488c0383bc32e4ce641140dce8fa031a8c5051c295c23cf61ee1e015e."
---

## Kontext
Die Bücherei schließt von Mi 18.11. bis einschließlich So 06.12.2026 zur Renovierung; Leihfristen werden verlängert. Gesagt: 12.11.2026; wer: Stadtbücherei Münster, Pressemitteilung der Stadt (SMS).

## Übersetzung
„Voraussichtlich“ → `voraussichtlich`, 0,80 (FORMAT.md §1.2). Ja, wenn belegt ist, dass die Bücherei am 07.12. (spätestens 08.12.) wieder geöffnet hat (Öffnungszeiten-Seite ohne Schließhinweis, Meldung, Lokalpresse). Längere Schließung: Nein.

## Begründung Computer
Renovierung von knapp drei Wochen in einem bestehenden Raum, Termin nur 3,5 Wochen voraus, vermutlich Malerarbeiten und Möbel. Solche kurzen Schließungen halten meist. Restrisiko Handwerker-Verzug im Dezember. Darum 0,85.
