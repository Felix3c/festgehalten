---
id: muenchen-2026-030
institution: Landeshauptstadt München
gesagt_von: 'Rathaus Umschau 224/2026 „Ersatzneubau der Treppenanlage am Leuchtenbergring“ (Baureferat)'
gesagt_am: 2026-11-20
quelle: https://ru.muenchen.de/2026/224/Ersatzneubau-der-Treppenanlage-am-Leuchtenbergring-127151
zitat: "Die Bauarbeiten am Ersatzneubau der Treppenanlage am Leuchtenbergring können voraussichtlich erst Mitte Dezember abgeschlossen werden."
frage: "Ist die neu gebaute Treppenanlage am Leuchtenbergring (zur Gleis-Unterführung und zum S-Bahn-Aufgang) bis einschließlich 31.12.2026 wieder für Fußgänger freigegeben?"
typ: ja_nein
pruefung_am: 2027-01-02
prognosen:
  - von: Landeshauptstadt München
    wert: 0.80
    hinterlegt_am: 2026-11-20
    art: voraussichtlich
  - von: Computer
    wert: 0.50
    hinterlegt_am: 2026-11-21
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-21
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, München dreizehnter Durchgang, Rathaus Umschau 224 vom 20.11.2026 gesichtet). Quelle am 21.11.2026 über holen.py abgerufen, Zitat wörtlich per Python gegen den Text geprüft."
  - am: 2026-11-21
    text: "Archiv: noch keine Wayback-Kopie (Sichern ruht). Der Halter hat eine lokale Kopie der am 21.11.2026 abgerufenen Quelle (nicht veröffentlicht), SHA-256 be28f925e5210c611b120676f4823a944226cf4fa04a9925f21b198271ae4e00."
---

## Kontext
Die Stadt wollte die 67 Jahre alte Treppe am Leuchtenbergring nur instand setzen. Nach dem Öffnen des Belags fand sie laut Rathaus Umschau vom 20.11.2026 erhebliche Mängel, vor allem fehlte eine tragfähige Unterkonstruktion. Jetzt wird die ganze Treppe samt Unterbau neu gebaut, „was eine Verlängerung der Baumaßnahme bis Jahresende zufolge hat“. Die Treppe bleibt bis dahin gesperrt, Fußgänger nutzen eine Umleitung, der Radweg zur Unterführung bleibt offen. Gesagt: 20.11.2026; wer: Landeshauptstadt München.

## Übersetzung
„Voraussichtlich erst Mitte Dezember“ ist ein Vorbehalt: `voraussichtlich`, 0,80. Die Stadt nennt selbst „bis Jahresende“ als äußeren Rahmen, deshalb gilt der 31.12.2026 als Frist, nicht der 15.12. Ja, wenn eine Meldung der Stadt, die Baustellenliste der Stadt oder die Lokalpresse zeigt, dass die Treppe bis einschließlich 31.12.2026 wieder begehbar ist. Nein, wenn sie am 31.12.2026 noch gesperrt ist, wenn die Stadt eine spätere Öffnung meldet oder wenn bis `pruefung_am` kein Beleg vorliegt. Steht die Baustelle am Stichtag noch in der amtlichen Baustellenliste, ist das ein Nein (FORMAT 2.6). Restarbeiten neben einer offenen Treppe zählen nicht.

## Begründung Computer
Die Arbeit wurde schon einmal verlängert, weil beim Öffnen Mängel auftauchten; aus Instandsetzung wurde Neubau. Neubau im Dezember hängt an Frost und Lieferzeiten, und zwei Wochen Puffer bis Jahresende sind wenig. Dafür spricht, dass die Stadt den Umfang jetzt kennt und selbst einen späten Termin nennt statt eines frühen. Rund 0,50. Hinterlegt am 21.11.2026, vor `pruefung_am`.
