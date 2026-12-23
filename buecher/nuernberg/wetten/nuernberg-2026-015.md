---
id: nuernberg-2026-015
institution: Stadt Nürnberg
gesagt_von: "Stadt Nürnberg, Nachrichten aus dem Rathaus „SÖR saniert Fahrbahn und Gehwege in der Krugstraße und Helmstraße“ (Servicebetrieb Öffentlicher Raum)"
gesagt_am: 2026-11-11
quelle: https://www.nuernberg.de/presse/mitteilungen/pm_28506.html
zitat: "Die Arbeiten dauern voraussichtlich bis Montag, 7. Dezember."
frage: "Sind die Sanierungsarbeiten an Fahrbahn und Gehwegen in der Krugstraße und der Helmstraße in Nürnberg bis zum Montag, 07.12.2026 abgeschlossen und die Vollsperrungen aufgehoben?"
typ: ja_nein
pruefung_am: 2026-12-08
prognosen:
  - von: Stadt Nürnberg
    wert: 0.80
    hinterlegt_am: 2026-11-11
    art: voraussichtlich
  - von: Computer
    wert: 0.50
    hinterlegt_am: 2026-11-20
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-20
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard Nürnberg-Buch, vierter Durchgang; Regel Großstadt-Bücher Felix 05.10./17.10.2026); Quelle am 13.11.2026 abgerufen, Zitat wörtlich gegen den Text geprüft."
  - am: 2026-11-20
    text: "Archiv: https://web.archive.org/web/20261112080111/https://www.nuernberg.de/presse/mitteilungen/pm_28506.html (vom Archiv selbst angelegt, am 20.11.2026 geprüft, die Kopie enthält das Zitat wörtlich und ist byte-gleich mit der Live-Seite vom 13.11.2026). Der Halter hat eine lokale Kopie der am 13.11.2026 abgerufenen Quelle (nur privat, nicht veröffentlicht), SHA-256 deb9060cd690477da91010ec1367e292835280422cee747f550bc88c6036beb1."
  - am: 2026-12-17
    text: "Nachprüfung 17.12.2026 (Claude für den Halter, Dauerlauf, Prüfrunde PT34): bleibt offen, kein Beleg in eine Richtung. (1) Die Meldungsliste der Stadt (press_release_new.json, Stand 17.12.2026, 157 Meldungen seit 11.11.) enthält nach pm_28506 keine Meldung mehr zur Krugstraße oder Helmstraße, weder Fertigmeldung noch Verlängerung; Sör meldet andere Abschlüsse durchaus (z. B. pm_28629 vom 02.12. „Umbau Kreuzung Äußere Cramer-Klett-Straße / Wöhrder Hauptstraße abgeschlossen“). (2) Die Projektseiten von Sör (https://www.nuernberg.de/internet/soer_nbg/krugstrasse.html und https://www.nuernberg.de/internet/soer_nbg/helmstrasse.html) nennen am 17.12. unverändert „von Montag, 23. November bis Montag, 7. Dezember 2026“ bzw. „von Montag 16. November, bis Montag 7. Dezember 2026“ und „Die Maßnahme wird in Vollsperrung durchgeführt“, ohne Hinweis auf Abschluss oder Verlängerung. Beide stehen weiter unter „Aktuelle Projekte“; das sagt nichts, dort steht z. B. auch die Rehhofstraße. (3) Die Quelle pm_28506 ist unverändert (gleiche SHA-256 wie am 13.11.). Eine fehlende Meldung ist kein Beleg. Keine Archivkopie angestoßen (Rechte-Filter für nuernberg.de, siehe Buch-Notiz 24.10.). Nächster Schritt: Halter fragt Sör (Kontaktseite) oder findet ein datiertes Foto/einen Bericht ab 07.12. Der Halter hat lokale Kopien vom 17.12.2026 (nur privat): krugstrasse.html SHA-256 c0f68aaafadb7b8bfebf5223fa6636622deb2dc9b6091389463c5542a0815465, helmstrasse.html SHA-256 3f06d07918950dc7c9ba738219bb44faf8377abe738ea7da10dc2c2e3aafd6a1, press_release_new.json SHA-256 f63c5558fc85c9f9d72f2debb11926566bb27e560d9550540dd7bdb5d93116d7."
---

## Kontext
SÖR erneuert zwei Straßen in schlechtem, nicht mehr verkehrssicherem Zustand: in der Helmstraße die Fahrbahn zwischen den Hausnummern 24 und 40 (ab 16.11.), in der Krugstraße Teile von Fahrbahn und Gehweg (ab 23.11.). Beide unter Vollsperrung, für beide nennt die Meldung den 7. Dezember als Ende. Gesagt: 11.11.2026; wer: Stadt Nürnberg (SÖR, Nachrichten aus dem Rathaus Nr. 1268).

## Übersetzung
„voraussichtlich“ → `voraussichtlich`, 0,80. Ja, wenn bis Montag, 07.12.2026 beide Baustellen fertig und für den Verkehr wieder offen sind (Meldung der Stadt, SÖR-Baustellenseite, datiertes Foto ohne Sperrung). Ist nur eine der beiden fertig, ist es ein Nein. `pruefung_am` ist der Folgetag.

## Begründung Computer
Zwei Straßen, eine davon in nur zwei Wochen, und das im Dezember: Asphalt braucht trockenes Wetter und Temperaturen über dem Gefrierpunkt. Kurze Fristen auf den Tag kippen schon bei einer Woche Frost. Dafür ist der Umfang klein und SÖR hat beide Straßen gleichzeitig eingeplant. Rund 0,50. Hinterlegt am 20.11.2026, vor `pruefung_am`.
