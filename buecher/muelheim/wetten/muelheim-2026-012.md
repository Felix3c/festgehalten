---
id: muelheim-2026-012
institution: Stadt Mülheim an der Ruhr
gesagt_von: 'Stadt Mülheim an der Ruhr, Amt für Verkehrswesen und Tiefbau (Meldung „Zwischen Brücke B1 und Essener Straße: Instandsetzung der Fahrbahndecke Walkmühlenstraße“)'
gesagt_am: 2026-11-04
quelle: https://cms.muelheim-ruhr.de/rathaus/aktuelles/aktuelle-meldungen/zwischen-bruecke-b1-und-essener-strasse-instandsetzung-der
zitat: "Von Montag, 9. bis einschließlich Freitag, 27. November 2026 wird die Fahrbahndecke der Walkmühlenstraße erneuert."
frage: Ist die Fahrbahndecke der Walkmühlenstraße zwischen der Brücke der B1 und der Essener Straße in Mülheim an der Ruhr bis zum 27.11.2026 erneuert und die Straße wieder ohne Vollsperrung befahrbar?
typ: ja_nein
pruefung_am: 2026-11-28
prognosen:
  - von: Stadt Mülheim an der Ruhr
    wert: 1.00
    hinterlegt_am: 2026-11-04
    art: angekuendigt
  - von: Computer
    wert: 0.65
    hinterlegt_am: 2026-11-06
    art: geschaetzt
ausgang: 0
aufgeloest_am: 2026-11-28
beleg_ausgang: https://cms.muelheim-ruhr.de/rathaus/aktuelles/aktuelle-meldungen/zwischen-bruecke-b1-und-essener-strasse-instandsetzung-der
vermerke:
  - am: 2026-11-06
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Mülheim dritter Durchgang: Übersicht „Aktuelle Meldungen“ der Stadt am 06.11.2026 gelistet, Meldungen vom 28.10.–05.11.2026 gelesen, nur diese mit prüfbarem Termin; robots.txt von cms.muelheim-ruhr.de erlaubt die Meldungen). Quelle am 06.11.2026 zweimal abgerufen, beide Abrufe byte-gleich, Zitat wörtlich."
  - am: 2026-11-06
    text: "Archiv: keine Kopie im Internet Archive (Sichern derzeit nicht freigegeben). Der Halter hat eine lokale Kopie der am 06.11.2026 abgerufenen Quelle, recherche/belege/2026-11-06-muelheim-walkmuehlenstrasse.html, SHA-256 ce775742bf5eea94593b6c0647ca30fb4db1a7a181c2865584596fecd879ab02."
  - am: 2026-11-28
    text: "Aufgelöst 28.11.2026 (Claude für den Halter, Dauerlauf, PT33): Nein. Die Stadt hat ihre eigene Meldung (gleiche Adresse, laut Übersicht am 26.11.2026) ergänzt, Titel »Instandsetzung der Fahrbahndecke Walkmühlenstraße verzögert sich«, abgerufen über holen.py: »++++UPDATE: Die Fräs- und Asphaltarbeiten verzögern sich. Durch die starken Regenfälle der letzten Woche und den aktuell anhaltenden Frost, muss die Walkmühlenstraße im betroffenen Abschnitt länger gesperrt bleiben als geplant. Abhängig vom Wetter der nächsten Tage geht das Amt für Verkehrswesen und Tiefbau davon aus, dass die Arbeiten Ende nächster Woche (4. Dezember) abgeschlossen werden können und die Straße wieder für den Verkehr freigegeben wird. ++++« Übersicht der Meldungen ebenso: »Die Arbeiten verlängern sich voraussichtlich bis zum 4. Dezember 2026.« Sperrung über den 27.11. hinaus, also Nein laut Lesart. Archiv: keine Kopie angelegt. Lokale Kopien (nicht veröffentlicht) SHA-256 aeb6816d429c7a6a1f7a9250bdcd1499abd8f5cdf0490eac48813aa0e5dff7d0 (Meldung) und b4cb3030193cba11a8e09b31958604ed84a4c9c6e863c56def26db56cee8b7a0 (Übersicht)."
---

## Kontext
Laut Meldung vom 04.11.2026 erneuert das Amt für Verkehrswesen und Tiefbau die Fahrbahndecke der Walkmühlenstraße zwischen der Brücke der B1 und der Essener Straße. Vom 9. bis 22. November laufen vorbereitende Arbeiten, die Straße ist dann Einbahnstraße Richtung Essener Straße. Vom 23. bis einschließlich 27. November wird gefräst und asphaltiert, dafür ist die Walkmühlenstraße zwischen Essener Straße und Tilsiter Straße voll gesperrt. Die Buslinie 151 wird umgeleitet. Am Ende der Meldung steht: „Das Amt für Verkehrswesen und Tiefbau weist darauf hin, dass es aufgrund der schlecht vorhersehbaren Witterungsbedingungen zu Verzögerungen im Bauablauf kommen kann.“ Gesagt: 04.11.2026; wer: Stadt Mülheim an der Ruhr, Mitteilungstext.

## Übersetzung
Der Satz mit dem Termin hat keinen Vorbehalt („wird … erneuert“) → `angekuendigt`, 1,00. Der allgemeine Hinweis auf das Wetter am Ende ändert diesen Satz nicht, er steht im Kontext. Stichtag Freitag 27.11.2026. Ja, wenn die neue Deckschicht auf dem genannten Abschnitt liegt und die Vollsperrung bis einschließlich 27.11.2026 aufgehoben ist (Meldung der Stadt, Hinweis der Ruhrbahn zur Linie 151, Lokalpresse wie WAZ Mülheim, datiertes Foto). Restarbeiten wie Markierungen ohne Vollsperrung sind kein Nein. Eine Verlängerung der Vollsperrung über den 27.11. hinaus ist ein Nein. `pruefung_am` ist der Folgetag.

## Begründung Computer
Referenzklasse kurze Deckenerneuerung auf einem Straßenabschnitt, Termin drei Wochen voraus, fünf Tage Fräsen und Asphalt Ende November. Dafür: Der Ablauf ist fest geplant, mit Umleitungen und Busumleitung schon angekündigt, und die Stadt hat die Vorarbeiten zwei Wochen vorgelagert. Dagegen: Asphalt braucht trockenes Wetter und Temperaturen über etwa fünf Grad; Ende November fallen dafür oft Tage aus, und die Stadt nennt das Wetter selbst als Risiko. Beim Dickswall musste sie im Oktober Markierungen wegen Regen verschieben (muelheim-2026-010). Rund 0,65. Hinterlegt am 06.11.2026, vor `pruefung_am`.
