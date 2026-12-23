---
id: muenchen-2026-031
institution: Landeshauptstadt München
gesagt_von: 'Rathaus Umschau 224/2026 „Unterführung Bodenseestraße“ (Münchner Stadtentwässerung)'
gesagt_am: 2026-11-20
quelle: https://ru.muenchen.de/2026/224/Unterfuehrung-Bodenseestrasse-127164
zitat: "Von Montag, 23. November, bis Freitag, 27. November, werden dafür die Bahnunterführungen in der Bodenseestraße vollständig gesperrt."
frage: "Sind die Bahnunterführungen in der Bodenseestraße am Samstag, 28.11.2026, wieder für den Autoverkehr ohne Umleitung befahrbar?"
typ: ja_nein
pruefung_am: 2026-11-28
prognosen:
  - von: Landeshauptstadt München
    wert: 1.00
    hinterlegt_am: 2026-11-20
    art: angekuendigt
  - von: Computer
    wert: 0.80
    hinterlegt_am: 2026-11-21
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-21
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, München dreizehnter Durchgang, Rathaus Umschau 224 vom 20.11.2026 gesichtet). Quelle am 21.11.2026 über holen.py abgerufen, Zitat wörtlich per Python gegen den Text geprüft."
  - am: 2026-11-21
    text: "Archiv: noch keine Wayback-Kopie (Sichern ruht). Der Halter hat eine lokale Kopie der am 21.11.2026 abgerufenen Quelle (nicht veröffentlicht), SHA-256 6d37a6364524b75353b75fbac3008fca3bbb23642a6fe1ff76076acee55483dd."
  - am: 2026-11-28
    text: "Vermerk, nicht aufgelöst (Dauerlauf, PT33 28.11.2026, über holen.py). Die städtische Liste stadt.muenchen.de/infos/baustellen-verkehrseinschraenkungen.html führt am Prüftag noch: »Bodenseestraße Unterführungen (Pasing - Westkreuz) Die Münchner Stadtentwässerung führt Arbeiten für die Herstellung von Sickerschächten durch. Bis Freitag, 27. November , werden dafür die Bahnunterführungen in der Bodenseestraße vollständig gesperrt.« Der Eintrag nennt weiter den 27.11. als Ende; keine Quelle meldet eine Verlängerung, Rathaus Umschau 23.–27.11. ohne Treffer. Streng nach FORMAT §2.6 hieße der stehende Eintrag Nein; er kann aber nur noch nicht gelöscht sein (Samstag). Eine Archivkopie der Liste vom Prüftag ist nicht angelegt. Lokale Kopie (nicht veröffentlicht) SHA-256 9a9a019ae7b9f255ed0da29afa825f294284a214849d29d863c5be1595ff4b90. Frage an den Halter: Nein nach §2.6 oder Nachblick? Nachblick PT33-N bis 05.12.2026."
---

## Kontext
Die Münchner Stadtentwässerung, ein Eigenbetrieb der Stadt, baut Sickerschächte. Dafür sperrt sie laut Rathaus Umschau vom 20.11.2026 die Bahnunterführungen in der Bodenseestraße (Aubing) von Montag, 23.11., bis Freitag, 27.11.2026, vollständig. Autos werden über Aubinger, Radolfzeller und Mainaustraße umgeleitet, Fuß- und Radverkehr läuft über den nördlichen Gehweg. Gesagt: 20.11.2026; wer: Landeshauptstadt München.

## Übersetzung
„Von Montag … bis Freitag“ ohne Vorbehalt → `angekuendigt`, 1,00. Ja, wenn die Unterführungen am 28.11.2026 wieder ohne Umleitung für Autos offen sind. Belege in dieser Reihenfolge: Meldung der Stadt, Baustellen- bzw. Verkehrsmeldungsliste der Stadt am 28.11.2026, Lokalpresse. Nein, wenn die Stadt eine Verlängerung meldet, wenn die Sperrung am 28.11.2026 noch in der amtlichen Liste steht (FORMAT 2.6) oder wenn bis `pruefung_am` kein Beleg vorliegt. Eine einzelne gesperrte Spur oder eine Baustellenampel zählt als offen.

## Begründung Computer
Kurze, fest datierte Vollsperrungen einer Stadtentwässerung für fünf Werktage halten meist; der Zeitraum ist eng gefasst und ohne „voraussichtlich“. Dagegen: Arbeiten im Boden unter einer Bahnstrecke können auf Leitungen oder Wasser stoßen, Ende November drohen Frost und Regen, und das Ja braucht einen Beleg für einen Samstag, den die Stadt selten eigens meldet. Rund 0,80. Hinterlegt am 21.11.2026, vor `pruefung_am`.
