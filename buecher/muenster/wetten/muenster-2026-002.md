---
id: muenster-2026-002
institution: Stadt Münster
gesagt_von: 'Stadt Münster (Amt für Immobilienmanagement), Mitteilungstext (Pressemitteilung „Ratsgymnasium feiert Richtfest am Erweiterungsbau")'
gesagt_am: 2026-06-12
quelle: https://pressemitteilungen.stadt-muenster.de/api/item/1219431
zitat: "Nach den Herbstferien startet die Schule in den neuen Räumen."
frage: Nutzt das Ratsgymnasium den Erweiterungsbau am Bohlweg bis einschließlich 06.11.2026 (erste Schulwoche nach den Herbstferien) für den Unterricht?
typ: ja_nein
pruefung_am: 2026-11-07
prognosen:
  - von: Stadt Münster
    wert: 1.00
    hinterlegt_am: 2026-06-12
    art: angekuendigt
  - von: Computer
    wert: 0.65
    hinterlegt_am: 2026-10-04
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-10-04
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Auftrag Guard weiterbauen, Felix 03.10.2026); Quelle abgerufen 04.10.2026."
  - am: 2026-10-04
    text: "Quelle ist die Schnittstelle des Presseportals der Stadt (Feld plain_article, Leerraum vereinheitlicht); Leseansicht derselben Mitteilung: https://www.stadt-muenster.de/aktuelles/pressemitteilungen#/item/1219431."
  - am: 2026-10-04
    text: "Archiv: https://web.archive.org/web/20261004170924/https://pressemitteilungen.stadt-muenster.de/api/item/1219431 (Zitat am 04.10.2026 wörtlich in der Archivkopie geprüft). Lokale Kopie der Quelle: recherche/belege/2026-10-04-muenster-item-1219431.json, SHA-256 88db73e698d6abb2d77ef1c09d072b64fa036aa43e32d574982049fad18ca140."
  - am: 2026-11-05
    text: "Vorab-Prüfgang vor pruefung_am (Dauerlauf): Presseportal-Schnittstelle api/items Seite 1–2 am 05.11.2026 über holen.py (SHA-256 ac43fbce…, eae0b191…, Mitteilungen bis 05.11. 12:55): keine Mitteilung zum Einzug des Ratsgymnasiums. Projektseite stadt-muenster.de/immobilien/bauprojekte/120-ratsgymnasium (SHA-256 726b3c94…) nennt weiter „Inbetriebnahme: geplant 4. Quartal“. Websuche ohne Bericht über den Einzug. Offen, kein Beleg; Prüfung am 07.11."
  - am: 2026-11-07
    text: "Prüftag 07.11.2026 (Dauerlauf, nur lesen): Presseportal-Schnittstelle api/items Seite 1–2 am 07.11.2026 ~00:55 über holen.py (SHA-256 93846581…, 0791560a…, Mitteilungen bis 06.11. 12:45): keine Mitteilung zum Einzug des Ratsgymnasiums. Projektseite 120-ratsgymnasium byte-gleich mit 05.11. (SHA-256 726b3c94…, weiter „Inbetriebnahme: geplant 4. Quartal“). Websuche ohne Bericht über den Einzug. Kein Beleg, nicht aufgelöst (Dauerlauf löst ohne Beleg nicht auf, Entscheidung über Nein beim Halter)."
---

## Kontext
Ratsgymnasium: Schule startet nach den Herbstferien 2026 im Erweiterungsbau. Gesagt: 12.06.2026 (Pressemitteilung „Ratsgymnasium feiert Richtfest am Erweiterungsbau"); wer: Stadt Münster (Amt für Immobilienmanagement), Mitteilungstext.

## Übersetzung
Vorbehalt: angekuendigt (1,00) → `angekuendigt`, 1,00. Stichtag 06.11.2026. Ja, wenn das in der Frage Genannte bis zum Stichtag eingetreten und öffentlich belegt ist. Beleg später: Mitteilung der Stadt, Internetseite der Schule, Westfälische Nachrichten. Ohne Beleg bis zum Prüftag: Nein. `pruefung_am` ist der Folgetag.

## Begründung Computer
Der Termin ist schon einmal gerutscht (Sommerferien → Herbstferien, Mitteilung 05.03.2026, Frost). Richtfest erst Mitte Juni, vier Monate für den Innenausbau eines fünfgeschossigen Baus sind knapp. Dafür spricht, dass die Stadt den Termin im Juni ohne Vorbehalt wiederholt hat. Rund 0,65. Hinterlegt am 04.10.2026, vor `pruefung_am`.
