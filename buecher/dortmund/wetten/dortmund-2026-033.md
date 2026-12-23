---
id: dortmund-2026-033
institution: Stadt Dortmund
gesagt_von: 'Stadt Dortmund, Pressestelle (Pressemitteilung „A45 in Marten: Die alte Brücke steht noch, die neue wird schon gebau[t]“); Vorhaben der Autobahn GmbH des Bundes, Niederlassung Westfalen'
gesagt_am: 2026-11-05
quelle: https://www.dortmund.de/newsroom/presse-mitteilungen/a45-in-marten-die-alte-bruecke-steht-noch-die-neue-wird-schon-gebau.html
zitat: "Wenn ab 28. April 2027 der Abbruch der alten Brücke beginnt, ist ein Großteil der neuen Brücke bereits gefertigt."
frage: Hat der Abbruch der alten A45-Brücke Martener Straße in Dortmund-Marten spätestens am 28.04.2027 begonnen?
typ: ja_nein
pruefung_am: 2027-04-29
prognosen:
  - von: Stadt Dortmund
    wert: 1.00
    hinterlegt_am: 2026-11-05
    art: angekuendigt
  - von: Computer
    wert: 0.55
    hinterlegt_am: 2026-11-06
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-06
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Dortmund dritter Durchgang: Sitemap dortmund.de über holen.py, 36 Newsroom-Einträge mit Änderung seit 04.11.2026, die 8 mit Bau- oder Terminbezug im Volltext gelesen). Quelle am 06.11.2026 zweimal abgerufen (auf der Seite datiert Do 5. November 2026, 10:00 Uhr), beide Abrufe byte-gleich, Zitat wörtlich. Der Titel der Seite endet tatsächlich auf „gebau“ (Tippfehler der Stadt)."
  - am: 2026-11-06
    text: "Archiv: keine Kopie im Internet Archive angelegt (Sichern derzeit nicht freigegeben). Der Halter hat eine lokale Kopie der am 06.11.2026 abgerufenen Quelle, recherche/belege/2026-11-06-dortmund-a45-martener.html, SHA-256 7d757028287899e3352ca00c6a7a72c22ffd69b773adeab5cca59b588c3ab756."
---

## Kontext
Die Brücke der A45 über die Martener Straße in Dortmund-Marten wird ersetzt. Bauherr ist die Autobahn GmbH des Bundes (Autobahn Westfalen, Projektleiter Sven Berkey), ausführende Firma Echterhoff. Laut der Mitteilung wurde am 2. November 2026 im Fertigteilwerk der Firma Rekers in Spelle der erste von 60 Brückenträgern betoniert, zwei Träger pro Woche folgen. Gleiche Quelle, Einleitung: „Ab April 2027 soll das Bauwerk ersetzt werden.“ Danach sollen in „gerade einmal acht Wochen Gleissperrung im Sommer 2027“ Pfeiler und Widerlager gebaut und die Träger aufgelegt werden, im folgenden Winter soll der Verkehr über das erste Teilbauwerk rollen. Die Wette steht im Dortmund-Buch, weil die Stadt den Termin in ihrer eigenen Pressemitteilung nennt (wie die H-Bahn mit DSW21, dortmund-2026-029, und der Emscher-Weg, dortmund-2026-032). Gesagt: 05.11.2026; wer: Stadt Dortmund, Pressestelle.

## Übersetzung
Der zitierte Satz nennt den Tag ohne Vorbehalt („Wenn ab 28. April 2027 der Abbruch … beginnt“) → `angekuendigt`, 1,00. Das „soll“ der Einleitung betrifft den Monat, nicht den Tag; die Wette folgt dem genaueren Satz. Ja, wenn bis einschließlich 28.04.2027 Abbrucharbeiten am alten Überbau begonnen haben (nicht nur Baustelleneinrichtung, Verkehrsumlegung oder Vorarbeiten) und das öffentlich belegt ist (Autobahn GmbH, Stadt Dortmund, Lokalpresse, Verkehrsmeldung zur Vollsperrung für den Abbruch). Beginnt der Abbruch später, auch nur um Tage: Nein. `pruefung_am` ist der Folgetag.

## Begründung Computer
Referenzklasse Autobahn-Ersatzneubau mit taggenau genanntem Abbruchbeginn knapp sechs Monate vorher: solche Tage verschieben sich häufig um Wochen (Vergabe, Genehmigung der Verkehrsführung, Wetter), Grundwert rund 0,45. Für die Stadt spricht, dass die Firma beauftragt ist, die Träger schon gefertigt werden und der Zeitplan an eine Gleissperrung der Bahn im Sommer 2027 gebunden ist; solche Sperrpausen werden lange im Voraus festgelegt und lassen wenig Spielraum nach hinten. Dagegen spricht, dass die Wette am genauen Tag hängt. Rund 0,55. Hinterlegt am 06.11.2026, vor `pruefung_am`.
