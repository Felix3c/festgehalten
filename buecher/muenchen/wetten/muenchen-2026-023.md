---
id: muenchen-2026-023
institution: Landeshauptstadt München
gesagt_von: 'Rathaus Umschau 214/2026 „Virginia-Depot: Öffentlichkeitsbeteiligung zu zwei Bauvorhaben"'
gesagt_am: 2026-11-06
quelle: https://ru.muenchen.de/2026/214/Virginia-Depot-Oeffentlichkeitsbeteiligung-zu-zwei-Bauvorhaben-126905
zitat: "Im Planungsumgriff liegt zudem eine Unterkunft zur temporären Unterbringung von Asylsuchenden. Diese befindet sich bereits im Bau. Die Eröffnung ist im 1. Halbjahr 2027 geplant."
frage: "Ist die Unterkunft zur temporären Unterbringung von Asylsuchenden auf dem Gelände des ehemaligen Virginia-Depots (Lerchenau) bis zum 30.06.2027 eröffnet?"
typ: ja_nein
pruefung_am: 2027-07-01
prognosen:
  - von: Landeshauptstadt München
    wert: 0.80
    hinterlegt_am: 2026-11-08
    art: voraussichtlich
  - von: Computer
    wert: 0.55
    hinterlegt_am: 2026-11-08
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-08
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Auftrag Guard weiterbauen, Felix 03.10.2026; Regel Großstadt-Bücher 05.10./17.10.2026). Quelle am 08.11.2026 über holen.py abgerufen, Zitat wörtlich; lokale Kopie recherche/belege/2026-11-08-ru-muenchen-214-virginia-depot.html, SHA-256 11353a6ca3103d1d67175d9a0a64a02ecdb4bf24e92d8dbc83f67795da2080e5. Archivkopie: keine (Frage 556 offen)."
---

## Kontext
Auf dem früheren Militärgelände Virginia-Depot in der Lerchenau (westlich der Schleißheimer Straße) plant die Stadt eine neue Berufsschule als Kompetenzzentrum Mobilität, die Stadtwerke planen eine Tiefengeothermie-Anlage. Der Bebauungsplan Nr. 1939e liegt vom 10.11. bis 10.12.2026 aus. Im selben Planungsumgriff entsteht schon jetzt eine Unterkunft für Asylsuchende; die Meldung sagt, sie sei „bereits im Bau“, und nennt die Eröffnung für das 1. Halbjahr 2027. Gesagt: 06.11.2026; wer: Landeshauptstadt München, Rathaus Umschau.

## Übersetzung
„ist … geplant“ ist ein Vorbehalt → `voraussichtlich`, 0,80. „im 1. Halbjahr 2027“ heißt bis 30.06.2027. Ja, wenn die Stadt (Rathaus Umschau, Sozialreferat, muenchen.de/infos/virginia-depot) oder die Lokalpresse bis dahin datiert meldet, dass die Unterkunft eröffnet ist oder erste Bewohner eingezogen sind. Nein, wenn bis zum 30.06.2027 keine solche Meldung vorliegt oder ein späterer Termin genannt wird. `pruefung_am` ist der Folgetag.

## Begründung Computer
Dafür: Der Bau läuft schon, temporäre Unterkünfte entstehen meist in Modul- oder Leichtbauweise, die Referenzklasse Modulbau/Interim liegt bei 0,50–0,55, und der Zeitraum ist mit einem halben Jahr breit. Dagegen: Die Meldung nennt weder Bauweise noch Platzzahl, Unterkünfte hängen oft an Betreiber-Vergabe und Brandschutzabnahme, und eine Eröffnung ohne eigene Pressemitteilung wäre schwer zu belegen. Rund 0,55. Hinterlegt am 08.11.2026, vor `pruefung_am`.
