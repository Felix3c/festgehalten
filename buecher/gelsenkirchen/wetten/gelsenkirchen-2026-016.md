---
id: gelsenkirchen-2026-016
institution: Stadt Gelsenkirchen
gesagt_von: 'Stadt Gelsenkirchen, Mitteilungstext (Pressemeldung „Bauanträge ab November online einreichen")'
gesagt_am: 2026-10-23
quelle: https://www.gelsenkirchen.de/de/_meta/aktuelles/artikel/73290-bauantraege-ab-november-online-einreichen
zitat: "Ab dem 1. November werden die Anträge nur noch digital entgegengenommen."
frage: Nimmt die Bauaufsicht der Stadt Gelsenkirchen ab dem 01.11.2026 Bauanträge nur noch digital entgegen?
typ: ja_nein
pruefung_am: 2026-11-02
prognosen:
  - von: Stadt Gelsenkirchen
    wert: 1.00
    hinterlegt_am: 2026-10-23
    art: angekuendigt
  - von: Computer
    wert: 0.80
    hinterlegt_am: 2026-10-28
    art: geschaetzt
ausgang: 1
aufgeloest_am: 2026-11-22
beleg_ausgang: https://www.gelsenkirchen.de/de/_meta/buergerservice/1680-baugenehmigung-im-vereinfachten-verfahren-beantragen
vermerke:
  - am: 2026-10-28
    text: "Hinterlegt durch Claude für den Halter (Dauerlauf, Guard reihum, Gelsenkirchen zweiter Durchgang, Pressemeldungen 02.–26.10.2026 aus der Liste der Stadt gesichtet (Seiten 1–5), die zehn mit Quelle „Stadt Gelsenkirchen“ und Termin im Volltext gelesen); Quelle am 28.10.2026 zweimal abgerufen, Zitat beide Male wörtlich."
  - am: 2026-10-28
    text: "Archiv: keine Kopie im Internet Archive (gelsenkirchen.de sperrt das Archiv, siehe gelsenkirchen-2026-015, und Sichern ist derzeit nicht freigegeben). Lokale Kopien vom 28.10.2026: recherche/belege/2026-10-28-gelsenkirchen-artikel-73290.html, SHA-256 4443028c812a87a392718534b9d65f7e5bb2e7280846b297916161cb7da3c7c2; Bürgerservice-Seite Baugenehmigung (www.gelsenkirchen.de/baugenehmigung, leitet weiter auf /de/_meta/buergerservice/1613) mit dem Hinweis „Ab dem 01.11.2026 werden Anträge nur noch digital entgegen genommen.“, recherche/belege/2026-10-28-gelsenkirchen-baugenehmigung-1613.html, SHA-256 a7f59dc5c3faaf96fc7de5a0aaf112f6a01308c9210d56a5029d609261a2ce7e."
  - am: 2026-11-02
    text: "Prüftag 02.11.2026 (Dauerlauf): nicht aufgelöst, offen. Pressemeldung und Bürgerservice-Seite Baugenehmigung am 02.11.2026 neu abgerufen; beide nennen weiter nur vorab »Ab dem 1. November«, die Seite: »Ab dem 1. November 2026 werden Anträge nur noch digital im Serviceportal entgegen genommen.« Das ist Ankündigung, kein Beleg für den Vollzug; gesucht wird eine Meldung der Stadt oder eine Seite ohne Papierweg nach dem Stichtag. Die Pressemeldung kündigt weitere Informationen zum digitalen Service an."
  - am: 2026-11-22
    text: "Aufgelöst durch Claude für den Halter (Dauerlauf, Guard reihum, Gelsenkirchen zehnter Durchgang). Ja: www.gelsenkirchen.de/baugenehmigung leitet am 22.11.2026 auf die Bürgerservice-Seite 1680 „Baugenehmigung im vereinfachten Verfahren beantragen“, dort wörtlich: „Hinweis: Die Antragstellung ist für Gelsenkirchen seit dem 1.11.2026 nur noch elektronisch über das Bauportal.NRW möglich.“ Damit nennt die Stadt die digitale Einreichung nach dem Stichtag als geltend, wie in der Übersetzung verlangt. Die Seite nennt keinen Papierweg. Die Pressemeldung vom 23.10. trägt am 22.11. keinen Hinweis auf eine Verschiebung, die am 22.11. gelesenen Meldungslisten auch nicht. Grenze des Belegs: Gelesen ist die Seite zum vereinfachten Verfahren, dem Regelfall laut Stadt, nicht die zum Verfahren für große Sonderbauten. Die am 02.11. benutzte Seite 1613 antwortet jetzt mit HTTP 404. Lokale Kopie: recherche/belege/2026-11-22-gelsenkirchen-baugenehmigung-1680.html, SHA-256 adcb435a855768e54f5b851895614340428656ffb1f2087f917f604a152c45cb."
---

## Kontext
Die Stadt stellt die Einreichung von Bauanträgen auf ein digitales Verfahren um; die Bürgerservice-Seite verweist für die Antragstellung auf das Bauportal NRW. In der Woche 26.–30.10.2026 ist das Referat Bauordnung und Bauverwaltung wegen der Umstellung nur eingeschränkt erreichbar; wer dringend einreichen muss, soll das noch analog tun. Gesagt: 23.10.2026 (Pressemeldung), dazu derselbe Termin als Hinweis auf der Bürgerservice-Seite; wer: Stadt Gelsenkirchen.

## Übersetzung
Kein Vorbehaltswort („Ab dem 1. November werden die Anträge nur noch digital entgegengenommen.“) → `angekuendigt`, 1,00. Ja, wenn die Stadt am oder nach dem 01.11.2026 die digitale Einreichung als geltend nennt (Bürgerservice-Seite, Pressemeldung, Bauportal NRW mit Gelsenkirchen als zuständiger Bauaufsicht) und keine Verschiebung bekannt ist. Nein, wenn die Stadt die Umstellung verschiebt oder ab dem 01.11.2026 weiter Papieranträge als regulären Weg annimmt. Einzelne Ausnahmen (z. B. Nachreichungen zu älteren Papieranträgen) schaden nicht. `pruefung_am` ist der Folgetag des Stichtags (01.11.2026 ist ein Sonntag, der 02.11. der erste Werktag mit dem neuen Verfahren).

## Begründung Computer
Referenzklasse kommunale Umstellung eines Antragswegs auf ein bestehendes Landesportal zu einem fest genannten Stichtag, angekündigt eine Woche vorher, mit bereits laufender Vorbereitungswoche: Solche Termine halten meist, weil das Portal schon läuft und nur die Behörde angeschlossen wird. Dagegen spricht: Die Stadt hatte in der Woche zuvor wegen einer PHP-Sicherheitslücke eingekaufte Online-Dienste abgeschaltet (Meldung 73295 vom 26.10.2026), und „weitere Informationen zum digitalen Service werden zeitnah bekanntgegeben“ heißt, dass noch nicht alles feststeht. Belegrisiko gering, weil die Stadtseite den Stand selbst nennt. Rund 0,80. Hinterlegt am 28.10.2026, vor `pruefung_am`.
