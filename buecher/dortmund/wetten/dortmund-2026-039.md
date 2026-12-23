---
id: dortmund-2026-039
institution: Stadt Dortmund
gesagt_von: 'Stadt Dortmund, Pressestelle / Tiefbauamt (Pressemitteilung „Das Tiefbauamt saniert Abschnitt der Tettenbachstraße in Hostedde“)'
gesagt_am: 2026-11-10
quelle: https://www.dortmund.de/newsroom/presse-mitteilungen/das-tiefbauamt-saniert-abschnitt-der-tettenbachstrasse-in-hostedde.html
zitat: "Das Tiefbauamt saniert vom 16. bis voraussichtlich 27. November die Fahrbahn der Tettenbachstraße in Höhe Hostedder Straße."
frage: Ist die Vollsperrung der Tettenbachstraße in Dortmund-Hostedde (Höhe Hostedder Straße) bis einschließlich 27.11.2026 aufgehoben?
typ: ja_nein
pruefung_am: 2026-11-28
prognosen:
  - von: Stadt Dortmund
    wert: 0.80
    hinterlegt_am: 2026-11-10
    art: voraussichtlich
  - von: Computer
    wert: 0.60
    hinterlegt_am: 2026-11-12
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-12
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Dortmund sechster Durchgang). Quelle am 12.11.2026 über holen.py abgerufen (auf der Seite datiert Di 10. November 2026, 13:00 Uhr), Zitat wörtlich; lokale Kopie recherche/belege/2026-11-12-dortmund-tettenbachstrasse.html, SHA-256 6285695b014dff3fe6961d865e36bfdacf79d678aebe2c7946e0f448e94c2ec6. Archiv: keine Kopie im Internet Archive angelegt (Sichern derzeit nicht freigegeben)."
  - am: 2026-11-28
    text: "Vermerk, nicht aufgelöst (Dauerlauf, PT33 28.11.2026, über holen.py). Die Pressemitteilung vom 10.11. steht unverändert (»vom 16. bis voraussichtlich 27. November … voll gesperrt«), kein Nachtrag. dortmund.de »Baustellen online« und verkehrslage.de Dortmund Seiten 1–4 nennen die Tettenbachstraße am 28.11. nicht; beide listen Nebenstraßen selten, das belegt nichts. Keine Pressemeldung zur Freigabe oder Verlängerung gefunden. Lokale Kopie Mitteilung (nicht veröffentlicht) SHA-256 fab27ad0ff02ef0cf77dc6625888f6f7895eb29dc7aa7c2b5a3c8002934cf8bb. Nachblick PT33-N bis 05.12.2026; ob »kein Beleg heißt Nein« greift, entscheidet der Halter."
---

## Kontext
Im Programm „Straßenoffensive“ saniert das Tiefbauamt die Fahrbahn der Tettenbachstraße in Höhe Hostedder Straße. Der Baubereich wird voll gesperrt, Umleitung über Hostedder Straße – Schleipstraße. Die Stadt schreibt selbst: „Die Sanierungsarbeiten im Zuge des Programms Straßenoffensive sind witterungsabhängig.“

## Übersetzung
Vorbehalt „voraussichtlich“ plus ausdrücklicher Wetter-Vorbehalt → `voraussichtlich`, 0,80. Ja, wenn die Tettenbachstraße bis einschließlich Freitag, 27.11.2026, wieder befahrbar ist. Nein, wenn der Baubeginn 16.11. verschoben wird und das Ende deshalb später liegt, wenn Stadt oder Presse eine Verlängerung melden oder die Vollsperrung am 28.11. noch besteht. Beleg später: Meldung der Stadt, Baustellenkarte mit Datum oder Lokalpresse. `pruefung_am` ist der Folgetag.

## Begründung Computer
Zwei Wochen für eine Fahrbahnsanierung an einem Abschnitt sind reichlich bemessen. Aber die Stadt nennt das Wetter selbst als Vorbehalt, und Ende November ist das Risiko für Frost und Dauerregen höher als bei der Richterstraße eine Woche früher. Rund 0,60. Hinterlegt am 12.11.2026, vor `pruefung_am`.
