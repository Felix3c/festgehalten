---
id: muenster-2026-028
institution: Stadt Münster
gesagt_von: 'Stadt Münster, Mitteilungstext (Pressemitteilung „Modell des LVM-Preußenstadions im Stadthaus 1")'
gesagt_am: 2026-11-17
quelle: https://pressemitteilungen.stadt-muenster.de/api/item/1232366
zitat: "Die Fertigstellung ist für Anfang 2028 geplant."
frage: Ist der Umbau des LVM-Preußenstadions an der Hammer Straße zum reinen Fußballstadion bis einschließlich 31.03.2028 fertiggestellt?
typ: ja_nein
pruefung_am: 2028-04-01
prognosen:
  - von: Stadt Münster
    wert: 0.80
    hinterlegt_am: 2026-11-17
    art: voraussichtlich
  - von: Computer
    wert: 0.40
    hinterlegt_am: 2026-11-18
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-18
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Münster zehnter Durchgang); Quelle abgerufen 18.11.2026 über holen.py, Zitat wörtlich per Textabgleich."
  - am: 2026-11-18
    text: "Quelle ist die Schnittstelle des Presseportals der Stadt (Feld plain_article); Leseansicht derselben Mitteilung: https://www.stadt-muenster.de/aktuelles/pressemitteilungen#/item/1232366."
  - am: 2026-11-18
    text: "Lokale Kopie der Quelle: recherche/belege/2026-11-18-muenster-item-1232366.json, SHA-256 64dcd3f77813a856b986525eee7fded7fba99723f53909cc65a01086a8b8dd58. Archivkopie noch offen."
---

## Kontext
Die Hellmich Unternehmensgruppe (Totalübernehmer, Dinslaken) modernisiert das LVM-Preußenstadion an der Hammer Straße und baut es zu einem reinen Fußballstadion um. Die Stadt Münster ist Bauherrin und Eigentümerin. Ein Modell im Maßstab 1:250 steht bis Januar 2027 im Stadthaus 1. Gesagt: 17.11.2026; wer: Stadt Münster, Pressemitteilung (SMS).

## Übersetzung
„geplant“ ist ein Vorbehalt → `voraussichtlich`, 0,80. „Anfang 2028“ → Stichtag 31.03.2028 (erstes Quartal), wie in den anderen Büchern; `pruefung_am` ist der Folgetag. Ja, wenn eine Meldung der Stadt, des Vereins oder der Lokalpresse belegt, dass der Umbau bis zum Stichtag fertiggestellt und das Stadion übergeben oder im Spielbetrieb mit allen Tribünen ist. Einzelne Restarbeiten im Umfeld (Außenanlagen, Photovoltaik) ohne Einfluss auf den Spielbetrieb zählen nicht dagegen. Fertigstellung nach dem Stichtag oder ohne Beleg: Nein.

## Begründung Computer
Referenzklasse großer Hochbau mit Termin über ein Jahr voraus (0,30–0,45). Für einen Totalübernehmer mit Festpreis spricht etwas, gegen den Termin spricht der Umbau bei laufendem Spielbetrieb in einem Bestandsstadion; Stadionumbauten in Deutschland rutschen häufig um ein oder mehrere Quartale. Darum 0,40. Hinterlegt am 18.11.2026, vor `pruefung_am`.
