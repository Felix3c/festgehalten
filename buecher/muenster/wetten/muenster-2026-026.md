---
id: muenster-2026-026
institution: Stadt Münster
gesagt_von: 'Stadt Münster, Amt für Immobilienmanagement, Mitteilungstext (Pressemitteilung „Baugenehmigung für Schulzentrum Kinderhaus erteilt")'
gesagt_am: 2026-11-13
quelle: https://pressemitteilungen.stadt-muenster.de/api/item/1232108
zitat: "Die Arbeiten sollen bis 2031 abgeschlossen sein."
frage: Sind Umbau und Sanierung des Schulzentrums Kinderhaus (Geschwister-Scholl-Realschule und Geschwister-Scholl-Gymnasium) bis einschließlich 31.12.2031 abgeschlossen?
typ: ja_nein
pruefung_am: 2032-01-01
prognosen:
  - von: Stadt Münster
    wert: 0.80
    hinterlegt_am: 2026-11-13
    art: voraussichtlich
  - von: Computer
    wert: 0.35
    hinterlegt_am: 2026-11-14
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-14
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Auftrag Guard weiterbauen, Felix 03.10.2026; Münster achter Durchgang); Quelle abgerufen 14.11.2026."
  - am: 2026-11-14
    text: "Quelle ist die Schnittstelle des Presseportals der Stadt (Feld plain_article); Leseansicht derselben Mitteilung: https://www.stadt-muenster.de/aktuelles/pressemitteilungen#/item/1232108."
  - am: 2026-11-14
    text: "Lokale Kopie der Quelle: recherche/belege/2026-11-14-muenster-item-1232108.json, SHA-256 9c54665b8fe1a66611f913385e699a8e85a439a81f600332f7fe910c6ec46f9a. Archivkopie noch offen."
---

## Kontext
Die Stadt hat die Baugenehmigung für Umbau und Sanierung des denkmalgeschützten Schulzentrums Kinderhaus erteilt. Größere Umbauarbeiten sollen ab Mitte 2027 starten, Gesamtkosten laut aktueller Planung rund 28,3 Mio. Euro. Während der Bauzeit Unterricht in einer Fertigbauklassen-Anlage (rund 1,9 Mio. Euro, Rat entscheidet am 09.12.2026), die bis Sommer 2031 zur Verfügung stehen soll. Gesagt: 13.11.2026; wer: Stadt Münster, Pressemitteilung (SMS).

## Übersetzung
„Sollen“ → `voraussichtlich`, 0,80 (FORMAT.md §1.2). „Bis 2031“ → zugunsten der Stadt gelesen als bis Ende 2031, Stichtag 31.12.2031; `pruefung_am` ist der Folgetag. Ja, wenn öffentlich belegt ist (Pressemitteilung der Stadt, Lokalpresse wie Westfälische Nachrichten, Ratsvorlage), dass Umbau und Sanierung beider Schulen bis zum Stichtag abgeschlossen sind und der Unterricht wieder im sanierten Gebäude stattfindet. Einzelne Restarbeiten an Außenanlagen ohne Einfluss auf den Schulbetrieb zählen nicht dagegen. Fertigstellung nach dem Stichtag oder ohne Beleg eines Abschlusses: Nein.

## Begründung Computer
Referenzklasse Hochbau, Termin über ein Jahr voraus (0,30–0,45). Sanierung im Bestand, denkmalgeschützt, mit Asbest in Innenwänden, Baustart erst Mitte 2027, Abschluss rund fünf Jahre voraus. Die Stadt hat die Ausweichklassen selbst nur bis Sommer 2031 eingeplant, also ohne Puffer bis zum Jahresende. Große Schulsanierungen im Bestand rutschen häufig um ein bis zwei Jahre. Darum 0,35. Hinterlegt am 14.11.2026, vor `pruefung_am`.
