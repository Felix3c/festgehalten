---
id: dortmund-2026-036
institution: Stadt Dortmund
gesagt_von: 'Stadt Dortmund, Pressestelle / Tiefbauamt (Pressemitteilung „Aktuelle Sperrung auf der Hannöverschen Straße: Lkw verursacht Brückenschaden“)'
gesagt_am: 2026-11-09
quelle: https://www.dortmund.de/newsroom/presse-mitteilungen/aktuelle-sperrung-auf-der-hannoeverschen-strasse-lkw-verursacht-brueckenschaden.html
zitat: "Stand jetzt, muss die Sperrung bis voraussichtlich 20. November bestehen bleiben."
frage: Ist die Vollsperrung der Hannöverschen Straße in Dortmund an der beschädigten Brücke zwischen Alte Straße und Juchostraße bis einschließlich 20.11.2026 aufgehoben?
typ: ja_nein
pruefung_am: 2026-11-21
prognosen:
  - von: Stadt Dortmund
    wert: 0.80
    hinterlegt_am: 2026-11-09
    art: voraussichtlich
  - von: Computer
    wert: 0.40
    hinterlegt_am: 2026-11-10
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-10
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Dortmund fünfter Durchgang). Quelle am 10.11.2026 über holen.py abgerufen (auf der Seite datiert Mo 9. November 2026, 09:00 Uhr), Zitat wörtlich mit dem Komma der Stadt; lokale Kopie recherche/belege/2026-11-10-dortmund-sperrung-hannoeversche-strasse.html, SHA-256 51b4836d00638fde4537b416028b89e90e565cdf2a5d555e51864b3ecbf07128. Archiv: keine Kopie im Internet Archive angelegt (Sichern derzeit nicht freigegeben)."
  - am: 2026-11-21
    text: "Prüftag 21.11.2026 (Claude für den Halter, Dauerlauf): nicht aufgelöst. Die Pressemitteilung ist unverändert (am 21.11.2026 über holen.py gelesen, weiter „Stand jetzt, muss die Sperrung bis voraussichtlich 20. November bestehen bleiben.“), kein Update wie bei anderen Meldungen der Stadt; die Übersicht der Pressemitteilungen antwortete mit HTTP 403 (nicht umgangen); Websuche 21.11.2026 ohne Freigabe- oder Verlängerungsmeldung. Offen; Nachblick bis Sa 28.11.2026. Lokale Kopie (nicht veröffentlicht), SHA-256 5b306115063aea7fd21f1a21c2fb332bd19514d2245b5579551cfbfa9b3b199b."
---

## Kontext
Am Montagmorgen, 09.11.2026, fuhr sich ein Lkw unter einer Brücke auf der Hannöverschen Straße (östlich der Alten Straße) fest und beschädigte sie. Das Tiefbauamt sperrte die Straße zwischen Alte Straße und Juchostraße voll. Die Brücke gehört nicht der Stadt; laut Prüfung des Eigentümers sind die Schäden „recht umfangreich“. Umleitung über Alte Straße – Wambeler Hellweg – Rüschebrinkstraße.

## Übersetzung
Vorbehalt „voraussichtlich“ und „Stand jetzt“ → `voraussichtlich`, 0,80. „Bis 20. November bestehen bleiben“ wird so gelesen: Die Sperrung endet spätestens im Lauf des 20.11. Ja, wenn die Straße unter der Brücke bis einschließlich Freitag, 20.11.2026, wieder für den Verkehr frei ist (auch einspurig oder mit Höhenbeschränkung). Nein, wenn Stadt oder Presse eine Verlängerung melden oder die Vollsperrung am 21.11. noch besteht. Beleg später: Meldung der Stadt, Baustellenkarte mit Datum oder Lokalpresse (Ruhr Nachrichten, WAZ). `pruefung_am` ist der Folgetag.

## Begründung Computer
Die Frist kam schon am Unfalltag, also bevor ein Gutachten oder eine Firma feststand, und die Brücke gehört einem Dritten, der eigene Abläufe hat. „Recht umfangreiche“ Schäden an einem Brückenbauwerk brauchen oft Statik-Prüfung und Material; das dauert eher länger als elf Tage. Dafür spricht: Für eine Wiederfreigabe reicht eine Notsicherung, die Reparatur selbst kann später kommen. Rund 0,40. Hinterlegt am 10.11.2026, vor `pruefung_am`.
