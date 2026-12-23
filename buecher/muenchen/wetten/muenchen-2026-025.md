---
id: muenchen-2026-025
institution: Landeshauptstadt München
gesagt_von: 'Rathaus Umschau 217/2026 „Hackerbrücke: Anpassung des Bauablaufs"'
gesagt_am: 2026-11-11
quelle: https://ru.muenchen.de/2026/217/Hackerbruecke-Anpassung-des-Bauablaufs-126967
zitat: "Die ursprünglich ab dem 9. November geplante zweite Bauphase kann aufgrund der Abweichungen zwischen den Bestandsplänen und der tatsächlichen Lage der vorhandenen Leitungen voraussichtlich erst am 30. November beginnen. Dann muss die Hackerbrücke für den motorisierten Individualverkehr voraussichtlich drei Wochen gesperrt werden."
frage: "Ist die Hackerbrücke nach der zweiten Bauphase bis zum 21.12.2026 wieder für den Kfz-Verkehr freigegeben?"
typ: ja_nein
pruefung_am: 2026-12-22
prognosen:
  - von: Landeshauptstadt München
    wert: 0.80
    hinterlegt_am: 2026-11-12
    art: voraussichtlich
  - von: Computer
    wert: 0.45
    hinterlegt_am: 2026-11-12
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-12
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Auftrag Guard weiterbauen, Felix 03.10.2026; Regel Großstadt-Bücher 05.10./17.10.2026). Quelle am 12.11.2026 über holen.py abgerufen, Zitat wörtlich; lokale Kopie recherche/belege/2026-11-12-ru-muenchen-217-hackerbruecke.html, SHA-256 fd4e1f72653af074cec16fcdaa793f2266e244e94bb5512c8a5c1118c07f9ec0. Archivkopie: keine (Frage 556 offen)."
  - am: 2026-11-14
    text: "Neue Meldung, keine Auflösung. Rathaus Umschau 219/2026 vom 13.11.2026 (Baustelle Hackerbrücke, https://ru.muenchen.de/2026/219/Hackerbruecke-127047): „Die Bauphase der Vollsperrung musste verschoben werden und findet nun von voraussichtlich Montag, 30. November, bis voraussichtlich Freitag, 18. Dezember, statt.“ Das geplante Ende liegt damit drei Tage vor dem Stichtag 21.12.; Frage und Prognosen bleiben unverändert (hinterlegt vor dieser Meldung). Abgerufen 14.11.2026 über holen.py, lokale Kopie recherche/belege/2026-11-14-ru-muenchen-219-hackerbruecke.html, SHA-256 ea2bc97ef392833aee9c6ea4e29ae58002ad23ce82e59c4ace0b391f983b94d3."
  - am: 2026-12-17
    text: "Neue Meldung, keine Auflösung (FORMAT §2.5: nicht vor pruefung_am). Rathaus Umschau 229/2026 vom 27.11.2026 (https://ru.muenchen.de/2026/229/Hackerbruecke-127286, abgerufen 17.12.2026 über holen.py, SHA-256 b9ae1cb7413c7f8b4e532a3e9083b6e87382eafcb5cedc908c51af74b4969e0e): Vollsperrung „voraussichtlich von Montag, 30. November, bis Freitag, 11. Dezember“; das geplante Ende rückt damit vom 18.12. auf den 11.12. vor. Beginn am 30.11. bestätigt Radio Oberland 30.11.2026 (SHA-256 fee9a0ceb5282d98c57b226f90da0ebc241895c14ab85a5f393bfb9c27b565d9). Ob die Brücke wieder offen ist, steht am 17.12. nirgends; die Baustellenliste der Stadt nennt weiter „bis Freitag, 11. Dezember“. Am 22.12. prüfen. Lokale Kopien in wettbuch-notizen/pt34-2026-12-17-zh/."
---

## Kontext
Am 11.11.2026 meldet das Baureferat, dass bei den Vorwegmaßnahmen zur Generalinstandsetzung der Hackerbrücke nicht verzeichnete Kabel und Rohre gefunden wurden. Die erste Bauphase im Gehweg auf der Ostseite verlängert sich bis Ende November. Die zweite Phase mit Vollsperrung für Kfz, geplant ab 09.11., beginnt voraussichtlich erst am 30.11. und dauert voraussichtlich drei Wochen. Fuß- und Radverkehr sowie Einsatzfahrzeuge bleiben auf der Brücke. Eine dritte Phase mit erneuter mehrwöchiger Vollsperrung ist vom 15.03. bis 12.05.2027 vorgesehen; sie zählt hier nicht. Gesagt: 11.11.2026; wer: Baureferat, Rathaus Umschau. Die ältere Wette muenchen-2026-018 fragte nach dem Ende der ursprünglich ab 09.11. geplanten Sperrung.

## Übersetzung
„voraussichtlich“ steht zweimal im Satz → `art: voraussichtlich`, 0,80. 30.11. plus drei Wochen = 21.12.2026. Ja, wenn Kfz am 21.12.2026 wieder über die Hackerbrücke fahren dürfen, auch mit eingeengten Spuren; ein Ja gilt auch, wenn die zweite Phase ohne Vollsperrung auskommt. Nein, wenn die Vollsperrung der zweiten Phase am 21.12.2026 noch besteht. Beleg: Meldung der Stadt, Baustellenübersicht oder Lokalpresse. `pruefung_am` ist der Folgetag.

## Begründung Computer
Dafür: Die Arbeit ist klar umrissen, die Stadt hat den Plan gerade erst an die gefundenen Leitungen angepasst, und vor Weihnachten will niemand eine gesperrte Innenstadtbrücke. Dagegen: Der Bauablauf ist schon einmal um drei Wochen gerutscht, genau wegen Überraschungen im Bestand, der Start selbst steht unter Vorbehalt, und im Dezember können Frost und Feiertage bremsen. Rund 0,45. Hinterlegt am 12.11.2026, vor `pruefung_am`.
