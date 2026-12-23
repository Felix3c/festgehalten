---
id: oberhausen-2026-016
institution: Stadt Oberhausen
gesagt_von: 'Stadt Oberhausen, Mitteilungstext (Pressemeldung „Großübung: Feuerwehr, Hilfsorganisationen und Polizei proben gemeinsamen Einsatz“)'
gesagt_am: 2026-11-09
quelle: https://www.oberhausen.de/de/index/rathaus/aktuelle-pressemeldungen/meldungen_2026/grossuebung_feuerwehr_hilfsorganisationen_und_polizei_proben_gemeinsamen_einsatz.php
zitat: "Rund 100 Einsatzkräfte üben am Samstag, 14. November 2026, in der Zeit von 8 bis etwa 13 Uhr den Masseanfall (MANV) von Verletzten infolge eines Bahnunglücks, bei dem von mindestens 20 verletzten Personen ausgegangen wird."
frage: Findet die angekündigte Großübung zum Massenanfall von Verletzten (Szenario Bahnunglück, Bahngelände Skagerrakstraße, Oberhausen) am Samstag, 14.11.2026, statt?
typ: ja_nein
pruefung_am: 2026-11-15
prognosen:
  - von: Stadt Oberhausen
    wert: 1.00
    hinterlegt_am: 2026-11-09
    art: angekuendigt
  - von: Computer
    wert: 0.80
    hinterlegt_am: 2026-11-10
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-11-10
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Oberhausen fünfter Durchgang; 7 neue Pressemeldungen seit 08.11., 3 gelesen). Quelle am 10.11.2026 abgerufen, Zitat wörtlich (Schreibweise „Masseanfall“ so im Original)."
  - am: 2026-11-10
    text: "Archiv: keine Kopie im Internet Archive angelegt (Sichern derzeit nicht freigegeben). Der Halter hat eine lokale Kopie der am 10.11.2026 abgerufenen Quelle, recherche/belege/2026-11-10-oberhausen-grossuebung-manv.html, SHA-256 61e1211c142f1da4c24efa2935b241141d9c1f4f0aef2eec5d1dcc512a831632."
  - am: 2026-11-15
    text: "Vermerk, keine Auflösung (Dauerlauf, Guard Prüftag 15.11.2026, über holen.py). Pressemeldungs-Liste der Stadt (https://www.oberhausen.de/de/index/rathaus/aktuelle-pressemeldungen.php, Abruf 15.11.2026, SHA-256 f7bd68b07aeacd23a44b0c05a2d817c086172563e72a90198eef4b1c0206e035) hat noch keinen Rückblick auf die Übung vom 14.11. und keine Absage. Noch kein öffentlicher Beleg, darum offen. Weiter suchen: Stadt, Feuerwehr Oberhausen, Polizei, WAZ Oberhausen."
---

## Kontext
Großübung von Berufsfeuerwehr, Freiwilliger Feuerwehr, ASB, Maltesern, DRK, Bundes- und Landespolizei und THW, unterstützt von einem Patiententransportzug der Feuerwehr Mülheim an der Ruhr. Szenario: Bahnunglück mit mindestens 20 Verletzten auf dem Bahngelände an der Skagerrakstraße, Grundlage ist der MANV-Plan der Feuerwehr Oberhausen. Anwohner wurden per Postwurfsendung informiert. Gesagt: 09.11.2026 (Pressemeldung); wer: Stadt Oberhausen, Mitteilungstext, mit Zitat des Beigeordneten Michael Jehn.

## Übersetzung
Vorbehalt: keiner im Satz („üben am Samstag, 14. November 2026“) → `angekuendigt`, 1,00. Stichtag ist der genannte Tag. Ja, wenn die Übung an diesem Tag am genannten Ort stattfindet und das öffentlich belegt ist; die Zahl der Einsatzkräfte („rund 100“) und die Uhrzeit zählen nicht. Abgesagt oder verschoben → Nein. Beleg später: Rückblick der Stadt oder der Feuerwehr Oberhausen, Polizei-Meldung, Lokalpresse (WAZ Oberhausen). `pruefung_am` ist der Folgetag.

## Begründung Computer
Referenzklasse Veranstaltung mit festem Datum (0,90–0,95, METHODE). Abzug, weil eine Übung mit Bahngelände von der Bahn und von echten Einsätzen abhängt (ein Großeinsatz am selben Tag kann sie kippen) und weil nicht sicher ist, dass danach jemand öffentlich berichtet; ohne Beleg kein Ja. Rund 0,80. Hinterlegt am 10.11.2026, vor `pruefung_am`.
