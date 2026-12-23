---
id: duisburg-2026-019
institution: Stadt Duisburg
gesagt_von: 'Duisburger Verkehrsgesellschaft AG (DVG), Pressemitteilung „Umbau der Haltestellen „Bärenstraße“ und „Pollenkamp“: Busse statt Bahnen auf einem Teil der Linie 903“'
gesagt_am: 2026-11-06
quelle: https://www.dvg-duisburg.de/die-dvg/news-presse/pressemitteilung/umbau-der-haltestellen-baerenstrasse-und-pollenkamp-busse-statt-bahnen-auf-einem-teil-der-linie-903
zitat: "Aufgrund des Umbaus der Haltestellen „Bärenstraße“ und „Pollenkamp“ wird die Straßenbahnlinie 903 der Duisburger Verkehrsgesellschaft AG (DVG) von Montag, 16. November, Betriebsbeginn, bis einschließlich Freitag, 18. Dezember 2026, Betriebsende, an der Haltestelle „Watereck“ getrennt."
frage: Fährt die Straßenbahnlinie 903 am Samstag, 19.12.2026, wieder durchgehend bis „Dinslaken Bahnhof“, ohne Schienenersatzverkehr wegen des Umbaus der Haltestellen „Bärenstraße“ und „Pollenkamp“?
typ: ja_nein
pruefung_am: 2026-12-20
prognosen:
  - von: Stadt Duisburg
    wert: 1.00
    hinterlegt_am: 2026-11-06
    art: angekuendigt
  - von: Computer
    wert: 0.75
    hinterlegt_am: 2026-11-06
    art: geschaetzt
ausgang: 1
aufgeloest_am: 2026-12-20
beleg_ausgang: https://www.dvg-duisburg.de/die-dvg/news-presse/pressemitteilung/dvg-hat-drei-bahnhaltestellen-im-duisburger-norden-modernisiert
vermerke:
  - am: 2026-11-06
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Duisburg vierter Durchgang); Quelle am 06.11.2026 zweimal abgerufen, beide Kopien byte-gleich, Zitat beide Male wörtlich. Abruf über das Werkzeug mit robots-Prüfung."
  - am: 2026-11-06
    text: "Archiv: keine Kopie gesichert. Der Halter hat eine lokale Kopie der am 06.11.2026 abgerufenen Quelle (nicht veröffentlicht), SHA-256 c3516de656acbf3b88bf2f9c22969425e5f6e1862aeafe4c8cf6f6d35b01f8c0."
  - am: 2026-12-20
    text: "Aufgelöst als Ja (1) (Dauerlauf, Guard Prüftag 20.12.2026, Abruf mit curl, robots.txt der DVG sperrt nur /typo3/). Beleg: DVG-Pressemitteilung vom 18.12.2026, dem letzten angekündigten Tag der Trennung: »Die Duisburger Verkehrsgesellschaft AG (DVG) hat seit Mitte Oktober die Straßenbahnhaltestellen „Watereck“, „Pollenkamp“ und „Bärenstraße“ der Linie 903 im Duisburger Norden modernisiert.« (SHA-256 ee9bc7dea5ac35e3a8627d77be9ca00c62726fa78ba3de5e6a6cfb2be86ffcdd). Amtliche Liste nach FORMAT §2.6: Die Seite „Aktuelle Verkehrsmeldungen“ (Abruf 20.12.2026, einen Tag nach dem Stichtag, SHA-256 c4e16d282eef85e6e66ef18d491925b68ca7fa064b67e6f9f65bb72d4bc02b11) führt den Umbau nicht mehr; für die 903 steht dort nur noch die Verstärkung zum Weihnachtsmarkt. Die Detailseite des Umbaus und die Pressemitteilung vom 06.11. (Quelle) liefern am 20.12.2026 HTTP 404. Kein Hinweis auf eine Verlängerung in der Pressemitteilungs-Liste (SHA-256 5691c478e9bff74bfcc9057230c0afd7eed0fbc9fe167697738ccc83fe77864f, neueste Meldung 18.12.2026). Grenzen des Belegs: Kein Satz der DVG nennt ausdrücklich den 19.12. als ersten Tag mit durchgehender Fahrt bis „Dinslaken Bahnhof“; die Liste vom Stichtag selbst ist nicht archiviert (Webarchiv: letzte Kopie 24.09.2026). Die VRR-Fahrplanauskunft (efa.vrr.de) sperrt per robots.txt jeden Abruf und wurde nicht als Beleg benutzt. Lokale Kopien: wettbuch-notizen/duisburg-belege/pruef-2026-12-20/."
---

## Kontext
Die DVG ist der Verkehrsbetrieb der Stadt Duisburg (DVV-Konzern), das Buch zählt ihre Mitteilungen zur Stadt. Während des Umbaus fahren die Bahnen der 903 nur bis „Watereck“, zwischen „Vierlinden“ und „Dinslaken Bahnhof“ fahren Busse im Schienenersatzverkehr, umgestiegen wird in „Vierlinden“. Die Sperrung schließt direkt an die Trennung wegen der Kehranlage Watereck an (duisburg-2026-014, bis 15.11.2026). Gesagt: 06.11.2026; wer: DVG, Pressemitteilung.

## Übersetzung
Kein Vorbehalt im Satz → `angekuendigt`, 1,00. Der letzte Tag mit getrennter Linie ist Freitag, 18.12.2026; gefragt ist der erste Betriebstag danach. Ja, wenn die 903 am 19.12.2026 laut DVG (Verkehrsmeldungen, Fahrplanauskunft, Mitteilung) wieder bis „Dinslaken Bahnhof“ fährt. Nein, wenn die DVG die Trennung wegen des Haltestellenumbaus verlängert. Eine Störung an diesem Tag aus anderem Grund (Unfall, Polizeieinsatz) zählt nicht als Nein. Ohne Beleg bleibt die Wette offen. `pruefung_am` ist der Folgetag.

## Begründung Computer
Referenzklasse: kurze, angekündigte Baustellen im Straßenbahnnetz mit festem Enddatum (wie duisburg-2026-014). Dafür: Das Ende ist auf den Tag und bis „Betriebsende“ genannt, die Ersatzbusse sind bestellt, und das Datum liegt kurz vor Weihnachten, wo ein Betrieb ungern Ersatzverkehr fährt. Dagegen: Zwei Haltestellen in gut fünf Wochen im Dezember umzubauen hängt an Frost und Regen, und Bauzeiten werden öfter verlängert als verkürzt. Rund 0,75. Hinterlegt am 06.11.2026, vor `pruefung_am`.
