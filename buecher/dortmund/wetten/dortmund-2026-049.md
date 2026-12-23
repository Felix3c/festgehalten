---
id: dortmund-2026-049
institution: Stadt Dortmund
gesagt_von: 'Stadt Dortmund, Newsroom (Nachricht „Klimafreundlich, kompakt und komfortabel: Neue Kreuzgrundschule wird ein Hingucker“)'
gesagt_am: 2026-11-18
quelle: https://www.dortmund.de/newsroom/nachrichten-dortmund.de/klimafreundlich-kompakt-und-komfortabel-neue-kreuzgrundschule-wird-ein-hingucker.html
zitat: "Umzug vom Altbau in den Neubau Ende August 2027"
frage: Hat die Kreuz-Grundschule in Dortmund bis zum 30.09.2027 den Unterricht im Neubau aufgenommen?
typ: ja_nein
pruefung_am: 2027-10-01
prognosen:
  - von: Stadt Dortmund
    wert: 0.80
    hinterlegt_am: 2026-11-18
    art: voraussichtlich
  - von: Computer
    wert: 0.55
    hinterlegt_am: 2026-11-21
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-21
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Dortmund elfter Durchgang). Quelle am 21.11.2026 über holen.py abgerufen (auf der Seite datiert Mi 18. November 2026, 11:14 Uhr), Zitat wörtlich per Textabgleich (Satzteil); lokale Kopie nicht im Repo, SHA-256 0f30ea1c9efa41ada3cdc8479c2316a35a4c7788fa414f9f60c6b81aaa25254a."
---

## Kontext
Die Städtische Immobilienwirtschaft baut im Kreuzviertel einen dreigeschossigen Neubau für die Kreuz-Grundschule als Holzmodul- und Systembau (Kleusberg mit Kresings, Münster). Grundsteinlegung war am Di 17.11.2026, zu sehen ist bisher nur die Bodenplatte. Der volle Satz der Stadt: „Auch Schulleiterin Karin Pratesi kann den Umzug vom Altbau in den Neubau Ende August 2027 kaum erwarten.“

## Übersetzung
Die Stadt nennt den Termin in ihrer eigenen Meldung, aber nur über die Vorfreude der Schulleiterin, nicht als eigene Zusage → `voraussichtlich`, 0,80 (wie dortmund-2026-040). „Ende August 2027“ plus ein Monat Puffer für den Umzug → Do 30.09.2027. Ja bei Meldung der Stadt oder der Schule über den ersten Unterricht im Neubau oder datiertem Foto vom Schulbetrieb dort. Nein, wenn bis dahin noch im Altbau oder einem Ausweichquartier unterrichtet wird. `pruefung_am` ist der Folgetag.

## Begründung Computer
Modulbau ist schneller als Massivbau, und die Module werden fertig angeliefert („geht es hier Schlag auf Schlag“). Neun Monate von der Bodenplatte bis zum Bezug sind aber knapp; Schulneubauten rutschen oft um einen Ferienblock, und ein Umzug mitten im Schuljahr wird dann meist auf die Herbstferien gelegt. Rund 0,55. Hinterlegt am 21.11.2026, vor `pruefung_am`.
