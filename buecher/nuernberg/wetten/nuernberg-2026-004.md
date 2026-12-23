---
id: nuernberg-2026-004
institution: Stadt Nürnberg
gesagt_von: "Stadt Nürnberg, Nachrichten aus dem Rathaus „Fahrtreppentausch am U-Bahnhof Lorenzkirche“ (U-Bahnbauamt)"
gesagt_am: 2026-08-21
quelle: https://www.nuernberg.de/presse/mitteilungen/pm_28011.html
zitat: "Im Anschluss erfolgt die Erneuerung der gegenüberliegenden, aufwärtsfahrenden Fahrtreppe bis Mitte November."
frage: "Ist am U-Bahnhof Lorenzkirche in Nürnberg die aufwärtsfahrende Fahrtreppe zwischen Bahnsteig und Lorenzer Passage bis zum Sonntag, 15.11.2026 erneuert und wieder in Betrieb?"
typ: ja_nein
pruefung_am: 2026-11-16
prognosen:
  - von: Stadt Nürnberg
    wert: 1.00
    hinterlegt_am: 2026-08-21
    art: angekuendigt
  - von: Computer
    wert: 0.60
    hinterlegt_am: 2026-10-24
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke:
  - am: 2026-10-24
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard Nürnberg-Buch; Regel Großstadt-Bücher Felix 05.10./17.10.2026); Quelle gelesen und am 24.10.2026 (~05:20 MESZ) abgerufen, Zitat wörtlich gegen den Text geprüft."
  - am: 2026-10-24
    text: "Archiv: https://web.archive.org/web/20260822070056/https://www.nuernberg.de/presse/mitteilungen/pm_28011.html (am 24.10.2026 geprüft, die Kopie enthält das Zitat wörtlich). Der Halter hat eine lokale Kopie der am 24.10.2026 abgerufenen Quelle (nur privat, nicht veröffentlicht), SHA-256 ca48e0fb17e06101f601b9d9b4c740185a43b662ffa5c5fc2f47ff021d040872."
  - am: 2026-11-16
    text: "Vermerk, keine Auflösung (Dauerlauf, Guard Prüftag 16.11.2026, über holen.py). Pressemeldungs-Liste der Stadt (https://www.nuernberg.de/presse/press_release_new.json, Abruf 16.11.2026, SHA-256 77f7fc8aeb2cf55606651a591eedfd878ce3b588506dcd2a3a517725c6cc785e, neueste Meldung 13.11.2026): nach pm_28217 vom 30.09. keine Meldung mehr zur Fahrtreppe Lorenzkirche, weder Freigabe noch Verschiebung. VAG-Seite „Rolltreppen in den U-Bahnhöfen“ (https://www.vag.de/aktuelles/aktuelle-meldungen/detail/rolltreppen-in-den-u-bahnhoefen, datiert 12.11.2026, Abruf 16.11.2026, SHA-256 f7b5c61d6899ecd90520eed3d557afbc0b9035fc01b4fa96344ae111d53c266b) nennt für Lorenzkirche nur: „Die aufwärtsfahrende Rolltreppe, die von der Verteilerebene zur Königsstraße führt, ist außer Betrieb.“ Das ist nach dem Wortlaut eine andere Anlage (Verteilerebene–Straße, nicht Bahnsteig–Lorenzer Passage); die gewettete Fahrtreppe steht dort nicht, aber ein Fehlen auf der Liste ist keine Meldung, dass sie läuft. Die VAG-Störungsseite (https://www.vag.de/fahrplan/fahrplanaenderungen-stoerungen, Abruf 16.11.2026, SHA-256 0edf0c88701bb636a4a575d79c3d0f7df40953bc1e7ba793fcc3942243151a2e) führt nur Aufzüge, keine Fahrtreppen. Die Startseite https://www.nuernberg.de/presse/mitteilungen/ lieferte HTTP 403. Noch kein öffentlicher Beleg, darum offen. Weiter suchen bis ~30.11.: Stadt/U-Bahnbauamt, VAG-Rolltreppenliste, datiertes Foto."
---

## Kontext
Das U-Bahnbauamt tauscht am Aufgang zur Lorenzer Passage beide Fahrtreppen nacheinander. Zuerst kam die abwärtsfahrende (Beginn 24.08., Plan „ab Anfang Oktober“). Eine spätere Meldung vom 30.09.2026 (Nachrichten aus dem Rathaus, pm_28217) sagt, die aufwärtsfahrende werde ab 05.10. außer Betrieb genommen und stehe „voraussichtlich ab Donnerstag, 12. November“ zur Verfügung. Nach dem Einbau prüfen U-Bahnbauamt, VAG und TÜV Süd die Anlage. Gesagt: 21.08.2026; wer: Stadt Nürnberg (U-Bahnbauamt, Nachrichten aus dem Rathaus).

## Übersetzung
„erfolgt … bis Mitte November“ ohne Vorbehalt → `angekuendigt`, 1,00. „Mitte November“ heißt bis 15.11.2026 (Lesart des Halters). Ja, wenn bis dahin die neue aufwärtsfahrende Fahrtreppe für Fahrgäste läuft (Meldung, VAG-Aufzugs- und Fahrtreppenstatus, datiertes Foto). `pruefung_am` ist der Folgetag.

## Begründung Computer
Die zweite Meldung bestätigt den Termin mit drei Tagen Puffer. Abnahmen durch den TÜV verschieben sich aber gern um ein paar Tage. Rund 0,60. Hinterlegt am 24.10.2026, vor `pruefung_am`.
