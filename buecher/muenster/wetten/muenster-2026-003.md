---
id: muenster-2026-003
institution: Stadt Münster
gesagt_von: 'Stadt Münster (Amt für Immobilienmanagement), Mitteilungstext (Pressemitteilung „Neubauten am Rats- und Freiherr-vom-Stein-Gymnasium im Herbst bezugsfertig")'
gesagt_am: 2026-03-05
quelle: https://pressemitteilungen.stadt-muenster.de/api/item/1211114
zitat: "Der Einzug der Schulen in die neuen Gebäude ist nun für die Herbstferien vorgesehen. … Auch der Einzug in den Neubau am Freiherr-vom-Stein-Gymnasium ist für die Herbstferien geplant."
frage: Nutzt das Freiherr-vom-Stein-Gymnasium seinen Erweiterungsbau bis einschließlich 06.11.2026 (erste Schulwoche nach den Herbstferien) für den Unterricht?
typ: ja_nein
pruefung_am: 2026-11-07
prognosen:
  - von: Stadt Münster
    wert: 0.80
    hinterlegt_am: 2026-03-05
    art: voraussichtlich
  - von: Computer
    wert: 0.60
    hinterlegt_am: 2026-10-04
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-10-04
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Auftrag Guard weiterbauen, Felix 03.10.2026); Quelle abgerufen 04.10.2026."
  - am: 2026-10-04
    text: "Quelle ist die Schnittstelle des Presseportals der Stadt (Feld plain_article, Leerraum vereinheitlicht); Leseansicht derselben Mitteilung: https://www.stadt-muenster.de/aktuelles/pressemitteilungen#/item/1211114."
  - am: 2026-10-05
    text: "Archiv: https://web.archive.org/web/20261004170725/https://pressemitteilungen.stadt-muenster.de/api/item/1211114 (Zitat am 05.10.2026 wörtlich in der Archivkopie geprüft; Archivkopie byte-gleich mit der lokalen Kopie). Lokale Kopie der Quelle: recherche/belege/2026-10-04-muenster-item-1211114.json, SHA-256 27ddd9ad03e2565260610fed8ace291d9556d3272cacbb4fe824c8bc7d5723c8."
  - am: 2026-11-05
    text: "Vorab-Prüfgang vor pruefung_am (Dauerlauf): Presseportal-Schnittstelle api/items Seite 1–2 am 05.11.2026 über holen.py (SHA-256 ac43fbce…, eae0b191…, Mitteilungen bis 05.11. 12:55): keine Mitteilung zum Einzug des Freiherr-vom-Stein-Gymnasiums. Projektseite stadt-muenster.de/immobilien/bauprojekte/985-freiherr-vom-stein-gymnasium (SHA-256 25780f41…) nennt weiter „Inbetriebnahme: geplant 4. Quartal“. Websuche ohne Bericht über den Einzug. Offen, kein Beleg; Prüfung am 07.11."
  - am: 2026-11-07
    text: "Prüftag 07.11.2026 (Dauerlauf, nur lesen): Presseportal-Schnittstelle api/items Seite 1–2 am 07.11.2026 ~00:55 über holen.py (SHA-256 93846581…, 0791560a…, Mitteilungen bis 06.11. 12:45): keine Mitteilung zum Einzug des Freiherr-vom-Stein-Gymnasiums. Projektseite 985-freiherr-vom-stein-gymnasium byte-gleich mit 05.11. (SHA-256 25780f41…, weiter „Inbetriebnahme: geplant 4. Quartal“). Websuche ohne Bericht über den Einzug. Kein Beleg, nicht aufgelöst (Dauerlauf löst ohne Beleg nicht auf, Entscheidung über Nein beim Halter)."
---

## Kontext
Freiherr-vom-Stein-Gymnasium: Einzug in den Erweiterungsbau in den Herbstferien 2026. Gesagt: 05.03.2026 (Pressemitteilung „Neubauten am Rats- und Freiherr-vom-Stein-Gymnasium im Herbst bezugsfertig"); wer: Stadt Münster (Amt für Immobilienmanagement), Mitteilungstext.

## Übersetzung
Vorbehalt: voraussichtlich → `voraussichtlich`, 0,80. Stichtag 06.11.2026. Ja, wenn das in der Frage Genannte bis zum Stichtag eingetreten und öffentlich belegt ist. Beleg später: Mitteilung der Stadt, Internetseite der Schule, Westfälische Nachrichten. Ohne Beleg bis zum Prüftag: Nein. `pruefung_am` ist der Folgetag.

## Begründung Computer
Gleiche Verschiebung wie am Ratsgymnasium; Richtfest hier schon am 12.05.2026, also einen Monat mehr Luft. Seitdem keine Mitteilung der Stadt zum Einzugstermin gefunden (ungeklärt, ob er hält). Einzüge in Schulbauten rutschen häufig um Wochen. Rund 0,60. Hinterlegt am 04.10.2026, vor `pruefung_am`.
