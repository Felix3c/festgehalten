---
id: nuernberg-2026-014
institution: Stadt Nürnberg
gesagt_von: "Stadt Nürnberg, Nachrichten aus dem Rathaus „Spielplatz am Aufseßplatz vorübergehend gesperrt“ (Gesundheitsamt)"
gesagt_am: 2026-10-23
quelle: https://www.nuernberg.de/presse/mitteilungen/pm_28399.html
zitat: "Sobald die Maßnahme abgeschlossen ist und der Spielplatz wieder sicher genutzt werden kann, wird die Spielfläche voraussichtlich Anfang Dezember 2026 wieder freigegeben."
frage: "Ist der Spielplatz am Aufseßplatz in Nürnberg bis zum Mittwoch, 09.12.2026 wieder für die Öffentlichkeit freigegeben?"
typ: ja_nein
pruefung_am: 2026-12-10
prognosen:
  - von: Stadt Nürnberg
    wert: 0.80
    hinterlegt_am: 2026-10-23
    art: voraussichtlich
  - von: Computer
    wert: 0.55
    hinterlegt_am: 2026-11-06
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-06
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard Nürnberg-Buch, zweiter Durchgang; Regel Großstadt-Bücher Felix 05.10./17.10.2026); Quelle am 06.11.2026 abgerufen, Zitat wörtlich gegen den Text geprüft."
  - am: 2026-11-06
    text: "Archiv: https://web.archive.org/web/20261026080112/https://www.nuernberg.de/presse/mitteilungen/pm_28399.html (vom Archiv selbst angelegt, am 06.11.2026 geprüft, die Kopie enthält das Zitat wörtlich und ist inhaltsgleich mit der Live-Seite). Der Halter hat eine lokale Kopie der am 06.11.2026 abgerufenen Quelle (nur privat, nicht veröffentlicht), SHA-256 340cfe594f69007fdeb76e7de57c8b303d142918c7584f40a21091e414a0b055."
  - am: 2026-12-17
    text: "Nachprüfung 17.12.2026 (Claude für den Halter, Dauerlauf, Prüfrunde PT34): bleibt offen, kein Beleg in eine Richtung. (1) Die Meldungsliste der Stadt (press_release_new.json, Stand 17.12.2026, dieselbe Kopie wie bei nuernberg-2026-015) enthält nach pm_28399 vom 23.10. keine Meldung mehr zum Spielplatz am Aufseßplatz, weder Freigabe noch Verlängerung; einzige spätere Aufseßplatz-Meldung ist pm_28516 vom 12.11. (Spielhallen, Bebauungsplan). Die Stadt meldet Wiederöffnungen von Spielplätzen sonst durchaus (z. B. pm_25134 „Spielplatz im Stadtpark ist wieder geöffnet“, 21.03.2025). (2) Eine Websuche am 17.12. findet nur die Berichte zur Sperrung von Ende Oktober (nn.de, nordbayern.de, t-online, infranken.de), keinen Bericht zur Freigabe. (3) Die Quelle pm_28399 ist unverändert (gleiche SHA-256 wie am 06.11.). Eine fehlende Meldung ist kein Beleg. Keine Archivkopie angestoßen (Rechte-Filter für nuernberg.de, siehe Buch-Notiz 24.10.). Nächster Schritt: datiertes Foto des Spielplatzes ohne Absperrung oder Auskunft des Gesundheitsamts zum Tag der Freigabe. Der Halter hat lokale Kopien vom 17.12.2026 (nur privat): pm_28399.html SHA-256 340cfe594f69007fdeb76e7de57c8b303d142918c7584f40a21091e414a0b055, press_release_new.json SHA-256 f63c5558fc85c9f9d72f2debb11926566bb27e560d9550540dd7bdb5d93116d7."
---

## Kontext
Der Spielplatz in der Nürnberger Südstadt ist wegen Rattenbefalls gesperrt. Das Gesundheitsamt legt auf dem Gelände Giftköder aus, solange bleibt die Fläche für alle zu. Dieselbe Meldung sagt vorher: „ab Mittwoch, 28. Oktober 2026, für voraussichtlich sechs Wochen gesperrt“. Gesagt: 23.10.2026; wer: Stadt Nürnberg (Gesundheitsamt, Nachrichten aus dem Rathaus Nr. 1192).

## Übersetzung
„voraussichtlich“ → `voraussichtlich`, 0,80. „Anfang Dezember 2026“ wird wie beim Jugendamt mit dem Datum gelesen, das dieselbe Meldung nennt: sechs Wochen ab dem 28.10.2026 sind Mittwoch, 09.12.2026. Ja, wenn der Spielplatz bis dahin wieder offen ist (Meldung der Stadt, datiertes Foto ohne Absperrung). Ob die Ratten danach wegbleiben, ist nicht Teil der Frage. `pruefung_am` ist der Folgetag.

## Begründung Computer
Sechs Wochen sind für eine Köderbekämpfung kein knapper Plan. Freigegeben wird aber erst, wenn das Gesundheitsamt keinen Befall mehr findet, und die Frist ist auf den Tag genau. Eine Woche Verzug reicht für ein Nein. Rund 0,55. Hinterlegt am 06.11.2026, vor `pruefung_am`.
