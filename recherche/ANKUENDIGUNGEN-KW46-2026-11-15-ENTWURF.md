# Ankündigungen KW 46 — Kandidaten für neue Wetten (Köln, Bonn, Düsseldorf, Essen, Dortmund)

**Zweck:** Wöchentliche Sammlung datierter, prüfbarer Ankündigungen der fünf Städte aus den eigenen Pressemitteilungen, als Vorrat für neue Wetten.
**Stand:** So 15.11.2026 (Wöchentlich KW 46). Zeitraum Sa 07.11.–So 15.11.2026. Geprüft: Köln, Essen, Dortmund. Bonn und Düsseldorf: nicht prüfbar, weiter gesperrt. Neueste Meldungen vom Fr 13.11. (Köln PM 28781, Essen 13.11., Dortmund 13.11.). Vom Wochenende 14./15.11. gibt es in keiner der drei Städte eine Meldung.
**Status:** ENTWURF. Nichts davon steht im Buch. Übernahme nur nach Felix' „steht“. IDs mit „?“ sind Vorschläge.

**Nächste freie Nummern** (`git ls-tree` über alle lokalen Zweige und origin, dazu Arbeitsbaum): **koeln 104, bonn 047, duesseldorf 048, essen 053, dortmund 042.**
**Wichtig:** Der tägliche Lauf („Guard reihum“) hat die stärksten Meldungen dieser Woche schon ins Buch übernommen (Zweig master, Commits 13.–14.11.): koeln-2026-099 (Führerscheinstellen Laurenzplatz, PM 28773), -100 (Haushaltssatzung 2027/2028 bekanntgemacht bis 31.12., PM 28774), -101 (Suchthilfezentrum Betreibervariante, PM 28775), -102 (360-Grad-Analyse Museum Ludwig, PM 28778), -103 (Marktstraße Südseite bis 30.04.2027, PM 28780); essen-2026-051 (Bürgeramt Borbeck bis 30.04.2027), -052 (Grugapark IGA-Lernorte); dortmund-2026-034 (Baubeschluss Reinoldi-Sporthalle im Dezember), -035 bis -041 (Brambauerstraße, Hannöversche Straße, Hansa Markt 06.01.2027, Richter-, Tettenbach-, Donar-, Ardeystraße). Die KW-45-Vorschläge koeln-099?/100?, essen-051?–055? und dortmund-034?–036? sind damit anders belegt; bei einer Übernahme alter Vorschläge neu nummerieren. Unten steht nur, was noch nicht im Buch ist.

**Methode:** Jeder Abruf nur über `python ~/allein/holen.py` (robots.txt, Abstand, offene Bot-Kennung). Rohkopien und Skripte: lokal, nicht veröffentlicht (Abrufliste `hol.log`, 74 Versuche: 64 geholt, 2 gesperrt, 8 Fehlschlag; Zitatprüfung `pruefung.txt`, Skript `scripts\pruefe.py`).
- **Köln:** PM ab 28765 einzeln geholt. Vergeben sind 28765–28781 (Mo 09.11. bis Fr 13.11.); 28772 und 28779 antworten mit HTTP 410 (Lücken). Ab 28782 HTTP 410, geprüft bis 28787 (6 in Folge). Aus Sa 07./So 08.11. gibt es keine PM.
- **Essen:** Liste „Pressemeldungen.de.jsp“ Seiten 1–6 (13.11. bis 05.11. zurück), 16 Einzelmeldungen 09.–13.11. nach Titel ausgewählt. Aus Sa 07./So 08.11. steht keine Meldung in der Liste.
- **Dortmund:** Sitemap aus der robots.txt (`/technisches/sitemap.xml`), 80 Newsroom-Einträge mit Änderungsdatum ab 07.11. (darunter die Newsroom-Startseite) (frühestes 09.11., spätestes 13.11.); davon 25 Seiten einzeln geholt (nach Titel). Wie in KW 45 enthalten einige PM-Fassungen im HTML keinen Meldungstext (Reinoldi, Nordbad, Hansa Markt, Wirtschaftsplan Sport- und Freizeitbetriebe, City-Konzept); dafür wurden die gleichnamigen Nachrichten gelesen. Die Listenseite wurde nicht versucht.
- **Zitate:** Jedes Zitat unten per Skript gegen die Rohkopie geprüft (Gleichheit nach Leerzeichen-Normalisierung; Leerzeichen vor Satzzeichen aus dem HTML-Umbruch toleriert), **24 von 24 bestanden**. Wo die Rohkopie Leerzeichen an ungewohnter Stelle hat („Kfz -Verkehr“, „( maengelmelder… )“), steht das Zitat so wie in der Rohkopie. SHA-256 = Fingerabdruck der Rohkopie (Abruf 15.11.2026).
- **Dublettenprüfung:** `git grep` über buecher/ und recherche/ in allen lokalen Zweigen und origin, dazu `grep` im Arbeitsbaum, nach Gleueler, nordseitig, Friedenspark, Drohne, Kerckhoff, Mängelmelder, Haushaltsbeschluss, „Haushalt 2027“, Gerhart-Hauptmann, Entgeltordnung, Kirmes, Hacheney, Niergarten, Wirtschaftsflächen, Kirchenkataster, Westfalenhütte, Nahmobilität, Unionstraße, Problemhäuser, Stockheide, Hatzper, Haus-Berge, Kitalotsen, Schaubaustelle: keine Wette zu den Kandidaten unten. Treffer gibt es in `recherche/belege/` (Rohkopien), in koeln-2026-103 (Gleueler Straße und Nordseite der Marktstraße nur im Kontext erwähnt, ohne eigene Frage), in essen-2026-052 (Schaubaustelle im Kontext), in dortmund-2026-021 (Niergartenstraße nur im Prüfvermerk) und in dortmund-2026-022 („Haushaltsentwurf am 12.11. eingebracht“, aufgelöst Ja; der Beschluss im Februar ist eine andere Frage).
- **Archiv:** Save Page Now nicht gemacht (kein Abruf außerhalb von holen.py). Bei Übernahme nachholen.
- **Übersetzung:** `art` nur mit den Werten aus FORMAT.md §1.2. „soll“, „geplant“, „vorgesehen“, „voraussichtlich“ → `voraussichtlich`, 0,80. Aussage ohne Vorbehalt → `angekuendigt`, 1,00. Wochentage per Python nachgerechnet.

---

## Gesperrt: nicht prüfbar

### Bonn — nicht prüfbar, gesperrt
holen.py Exit 3 auf `https://www.bonn.de/pressemitteilungen/` („robots.txt sperrt ClaudeBot“, Abruf 15.11.). Kein Umweg versucht. 0 Kandidaten, Zeitraum ungeklärt.

### Düsseldorf — nicht prüfbar, gesperrt
holen.py Exit 3 auf `https://www.duesseldorf.de/medienportal/pressedienst-archiv` („robots.txt sperrt anthropic-ai“, Abruf 15.11.). Kein Umweg versucht. 0 Kandidaten, Zeitraum ungeklärt.
**Für Felix (wie KW 44/45):** Ob holen.py bei Düsseldorf künftig nur ClaudeBot prüfen darf, ist seine Entscheidung. In diesem Lauf nicht geändert.

---

## Dortmund (7 + 1 Vermerk)

### dortmund-2026-042? — Haushalt 2027: Ratsbeschluss im Februar 2027

- **Zitat:** „Der Haushaltsbeschluss ist derzeit für Februar 2027 vorgesehen. Daran schließt sich das Genehmigungsverfahren bei der Bezirksregierung an.“ Und: „Das macht auch die derzeitige Zeitplanung noch unsicher.“
- **Quelle:** https://www.dortmund.de/newsroom/presse-mitteilungen/stadt-dortmund-bringt-haushaltsentwurf-2027-und-memorandum-2030-ein.html — Pressemitteilung vom Do 12.11.2026. SHA-256 `465040a8d6b4c765ee49726072dd244e2c221a7da50f752a17fd77bac6e684cb`. Bestätigt in der Rats-Nachricht vom Fr 13.11.: „Der Rat entscheidet voraussichtlich im Februar 2027 über den Haushalt.“ (https://www.dortmund.de/newsroom/nachrichten-dortmund.de/problemhaeuser-nordbad-und-neue-hilfen-fuer-suchtkranke-das-hat-der-rat-entschieden.html, SHA-256 `1fd93b89d814c02d30e46d2232b99c762ac0923a77564cc0216767369e18ae67`).
- **Vorschlag Frage:** Hat der Rat der Stadt Dortmund bis zum 28.02.2027 die Haushaltssatzung 2027 beschlossen?
- **Übersetzung:** „vorgesehen“ / „voraussichtlich“ → `voraussichtlich`, 0,80. Februar → Monatsende So 28.02.2027. Prüfung 01.03.2027. Ja bei Beschluss im Ratsinformationssystem oder PM der Stadt mit Datum. Die Genehmigung durch die Bezirksregierung gehört nicht zur Frage.
- **Schwäche:** Die PM nennt selbst den Vorbehalt (drohende Haushaltssicherung). Die Vorab-Nachricht vom 11.11. sagt nur „voraussichtlich Anfang 2027“.
- **Einschätzung:** stark. Klarer Beleg, gut 3 Monate Laufzeit, echte Unsicherheit wegen Defizit von 488 Mio. €. Folgewette zu dortmund-2026-022 (Einbringung, Ja).

### dortmund-2026-043? — Gerhart-Hauptmann-Grundschule Schüren: fertig im ersten Halbjahr 2030

- **Zitat:** „Der Rat hat nun die konkrete Planung und Umsetzung des Neubauvorhabens beschlossen.“ Und: „Der Baubeginn ist für den Sommer 2027 vorgesehen; die Fertigstellung soll im ersten Halbjahr 2030 erfolgen.“
- **Quelle:** Rats-Nachricht vom Fr 13.11.2026 (URL und SHA-256 wie bei dortmund-2026-042?). Der Schulname steht nur in der Vorab-Nachricht vom Mi 11.11.: „Die Gerhart-Hauptmann-Grundschule in Schüren soll ein neues, dreigeschossiges Schulgebäude und eine Zweifach-Sporthalle bekommen.“ (https://www.dortmund.de/newsroom/nachrichten-dortmund.de/sparen-investieren-die-stadt-gestalten-das-sind-die-themen-im-rat.html, SHA-256 `2a2b97d51325d1428caccc14cb46cd12ff32a254ed1d76259c08161e51a72af7`). Kosten laut beiden Texten rund 40,4 Mio. €.
- **Vorschlag Frage:** Ist der Neubau (dreigeschossiges Schulgebäude und Zweifach-Sporthalle) der Gerhart-Hauptmann-Grundschule in Dortmund-Schüren bis zum 30.06.2030 fertiggestellt?
- **Übersetzung:** „soll“ → `voraussichtlich`, 0,80. Erstes Halbjahr → So 30.06.2030. Prüfung 01.07.2030.
- **Schwäche:** Sehr lange Laufzeit (über 3,5 Jahre). In der Rats-Nachricht fehlt der Schulname (im Abruf steht er in einem Link, der im Text nicht mitkommt); die Zuordnung stützt sich auf die Vorab-Nachricht mit gleichem Betrag und Wortlaut. Haushaltslage siehe dortmund-2026-042?.
- **Einschätzung:** mittel bis stark. Ratsbeschluss liegt vor, Eröffnung einer Schule wird sicher gemeldet.

### dortmund-2026-044? — Gerhart-Hauptmann-Grundschule: Baubeginn Sommer 2027

- **Zitat:** wie dortmund-2026-043? („Der Baubeginn ist für den Sommer 2027 vorgesehen …“).
- **Quelle:** wie dortmund-2026-043?.
- **Vorschlag Frage:** Hat der Bau des Neubaus der Gerhart-Hauptmann-Grundschule in Dortmund-Schüren bis zum 22.09.2027 begonnen?
- **Übersetzung:** „vorgesehen“ → `voraussichtlich`, 0,80. „Sommer 2027“ als Ende des kalendarischen Sommers gelesen, Mi 22.09.2027 (Auslegung; strenger wäre der meteorologische Sommer, Di 31.08.2027 — Felix entscheidet). Prüfung 23.09.2027. Ja bei PM zu Spatenstich oder Baustart, oder datiertem Foto der Baustelle.
- **Schwäche:** „Baubeginn“ ist dehnbar (Baufeldfreimachung oder erster Spatenstich). Hängt an der Haushaltsgenehmigung.
- **Einschätzung:** mittel. Kürzer als die Fertigstellung, gute Vorprüfung für dortmund-2026-043?.

### dortmund-2026-045? — Kirmesentgelte: Rat entscheidet im Dezember

- **Zitat:** „Der Verwaltungsvorstand hat den Entwurf einer neuen Entgeltordnung zur Kenntnis genommen. Nun werden die politischen Gremien beteiligt – im Dezember entscheidet der Rat der Stadt.“ Dazu: „Wer mit einem Fahrgeschäft, einem Verkaufsstand oder einem anderen Angebot an den Dortmunder Traditionskirmessen teilnimmt, soll ab 2027 durchschnittlich zehn Prozent mehr bezahlen.“
- **Quelle:** https://www.dortmund.de/newsroom/presse-mitteilungen/stadt-moechte-traditionskirmessen-langfristig-sichern-kirmesgebuehren-sollen-ab-2027-um-zehn-prozent-steigen.html — Pressemitteilung vom Di 10.11.2026 (Sitemap: geändert 11.11.). SHA-256 `6d9af3f5d35eea0a978eb4d9620c1ddb58cc96261860c4e9bfc990abc89588a5`.
- **Vorschlag Frage:** Hat der Rat der Stadt Dortmund bis zum 31.12.2026 die neue Entgeltordnung für die Traditionskirmessen beschlossen?
- **Übersetzung:** „entscheidet“ ohne Vorbehalt → `angekuendigt`, 1,00. Dezember → Do 31.12.2026. Prüfung 01.01.2027. „Entscheiden“ heißt nicht „zustimmen“; die Frage verlangt einen Beschluss der Entgeltordnung (gleiche Strenge wie dortmund-2026-034).
- **Schwäche:** Kleines Thema, die zehn Prozent sind Durchschnitt; eine Wette auf die Höhe wäre schwer zu belegen. Beleg im Ratsinformationssystem.
- **Einschätzung:** mittel. Kurz, sauberer Termin, gleiche Dezember-Sitzung wie dortmund-2026-034.

### dortmund-2026-046? — Verkehrskonzept Hacheney: Ratsentscheidung im Dezember

- **Zitat:** „Das Ergebnis ist ein integriertes Handlungskonzept, über das der Rat der Stadt im Dezember entscheiden soll.“ Dazu: „Die Stadt saniert die Straße voraussichtlich im Frühjahr 2027 innerhalb von rund acht Wochen und prüft danach die formalen Voraussetzungen für die feste Anordnung von Tempo 30.“ (gemeint: Hacheneyer Kirchweg)
- **Quelle:** https://www.dortmund.de/newsroom/presse-mitteilungen/wie-der-verkehr-in-hacheney-verbessert-werden-kann.html — Pressemitteilung vom Do 12.11.2026. SHA-256 `f77dfb2ec9ef6c14242729091e52b2aecfa1fc6e5b3461079923e8fcd3feae8b`.
- **Vorschlag Frage:** Hat der Rat der Stadt Dortmund bis zum 31.12.2026 das integrierte Handlungskonzept Verkehr für Hacheney beschlossen?
- **Übersetzung:** „soll“ → `voraussichtlich`, 0,80. Prüfung 01.01.2027.
- **Schwäche:** Die Sanierung des Hacheneyer Kirchwegs („voraussichtlich im Frühjahr 2027“) wäre eine zweite Wette bis So 20.06.2027 (Ende des kalendarischen Frühlings, Auslegung); deren Beleg (Baustellenmeldung) ist unsicherer.
- **Einschätzung:** mittel. Klarer Beleg, gleiche Sitzung wie dortmund-2026-045?.

### dortmund-2026-047? — Niergartenstraße (Schüren): Kanal und Fahrbahn in rund acht Monaten

- **Zitat:** „Die gemeinsamen Arbeiten von Eigenbetrieb Stadtentwässerung und Tiefbauamt beginnen am Montag, 16. November.“ Und: „Insgesamt rund acht Monate Bauzeit sind für das Projekt vorgesehen. Zwischen dem 18. Dezember und 11. Januar werden die Arbeiten für eine Weihnachtspause unterbrochen.“
- **Quelle:** https://www.dortmund.de/newsroom/presse-mitteilungen/stadt-baut-neuen-abwasserkanal-neue-fahrbahn-und-gehwege-in-der-niergartenstrasse-in-schueren.html — Pressemitteilung vom Di 10.11.2026. SHA-256 `773094e20e88cb1f3fbfb367c4f162842191f7c1cd812a144d17578481ec7ca2`. Kosten laut PM rund 1,25 Mio. €.
- **Vorschlag Frage:** Sind Kanalbau, Fahrbahn- und Gehwegerneuerung in der Niergartenstraße in Dortmund-Schüren bis zum 16.07.2027 abgeschlossen und die Sperrung aufgehoben?
- **Übersetzung:** „vorgesehen“ → `voraussichtlich`, 0,80. 16.11.2026 + acht Monate = Fr 16.07.2027. Prüfung 17.07.2027.
- **Schwäche:** Ob die gut drei Wochen Weihnachtspause in den acht Monaten stecken, sagt die PM nicht. Wer sie herausrechnet, kommt auf etwa Mo 09.08.2027 (Felix entscheidet). „rund“ lässt Spielraum. Beleg über Baustellenkarte oder Abschlussmeldung.
- **Einschätzung:** mittel. Mittlere Laufzeit, klares Startdatum.

### dortmund-2026-048? — Wirtschaftsflächenstrategie liegt im Sommer 2027 vor

- **Zitat:** „Die neue Wirtschaftsflächenstrategie wird voraussichtlich im Sommer 2027 vorliegen.“
- **Quelle:** https://www.dortmund.de/newsroom/presse-mitteilungen/dortmund-will-vorhandenes-potenzial-bei-wirtschaftsflaechen-gezielt-entwickeln.html — Pressemitteilung vom Di 10.11.2026 (Wirtschaftsflächenmonitoring 2026). SHA-256 `b84c44232ab09d9a895ca511b8f1d79169127061c5a17c4a5f3cb80493fea79f`.
- **Vorschlag Frage:** Liegt die Wirtschaftsflächenstrategie der Stadt Dortmund bis zum 22.09.2027 öffentlich vor (als Veröffentlichung oder als Vorlage im Ratsinformationssystem)?
- **Übersetzung:** „voraussichtlich“ → `voraussichtlich`, 0,80. „Sommer“ wie bei dortmund-2026-044? → Mi 22.09.2027 (Auslegung). Prüfung 23.09.2027.
- **Schwäche:** „vorliegen“ ist nicht „veröffentlicht“; die Frage verlangt Öffentlichkeit, das ist strenger als die PM.
- **Einschätzung:** schwach bis mittel. Papier-Termin, aber gut prüfbar über das Ratsinformationssystem.

**Vermerk zu dortmund-2026-034 (im Buch, keine neue Wette):** Die Rats-Nachricht vom Fr 13.11. meldet: „In welchem Standard diese gebaut wird, hat der Rat noch nicht entschieden, sondern die Beratung zurück in den zuständigen Ausschuss gegeben.“ (Quelle wie dortmund-2026-042?). Die Vorab-Nachricht vom 11.11. sagt: „Der Rat soll im Dezember über den Bau entscheiden.“ (Quelle wie dortmund-2026-043?). Damit ist der Widerspruch der PM vom 06.11. (12.11. oder Dezember) erklärt: Am 12.11. lag das Thema im Rat und ging zurück in den Ausschuss. Die Frage von dortmund-034 (Baubeschluss im Dezember) bleibt offen; Felix kann das als Vermerk eintragen.

Geprüft und verworfen (Dortmund): Reinoldi, Brambauerstraße, Hannöversche Straße, Hansa Markt, Richter-, Tettenbach-, Donar-, Ardeystraße (stehen als dortmund-2026-034 bis -041 im Buch), Nordbad (Betrieb seit 10.11. eingestellt; Betonsanierung vom Rat in den Sportausschuss gegeben; Neubau „frühestens 2031“ ist keine Zusage), City-Konzept (beschlossen 12.11.; Grafenhof schließt höchstens sechs Monate nach Inbetriebnahme der Unionstraße, ohne Datum; 24 Stellen ab 2027 „sieht die Vorlage vor“), Problemhäuser-Fonds (rund acht Immobilien bis 2030 „beabsichtigt“, Beleg unklar), Westfalenhütte (bis Ende 2027 „klären“, kein prüfbares Ergebnis), Beirat Nahmobilität „noch im Dezember“ neu konstituiert (klein, Beleg unsicher), Abwassergebühren 2027 (Rats-Nachricht: schon zugestimmt), Kirchenkataster mit Steckbriefen bis Sommer 2027 (interne Arbeit, Veröffentlichung nicht zugesagt), Wirtschaftsplan Sport- und Freizeitbetriebe 2027 (nur Jahresangaben, Gremien beraten noch), Parkleitsystem (kein Termin), A40 Kley bis spätestens 18.12. und A45-Sperrung ab 28.04.2027 (Autobahn Westfalen, nicht die Stadt), Fahrradzone Grüningsweg (erledigt), Kultur- und Begegnungszentrums-Meldungen.

---

## Köln (3)

### koeln-2026-104 (übernommen 16.11., `438996b`) — Brücke Gleueler Straße (Decksteiner Weiher): drei Monate Sperrung ab 18.01.2027

- **Zitat:** „Die Stadt Köln beginnt ab Montag, 18. Januar 2027, mit Instandsetzungsarbeiten an der Straßenbrücke Gleueler Straße, die über den Kanal des Decksteiner Weihers führt.“ Und: „Die Gleueler Straße wird während der Arbeiten für drei Monate für den Kfz -Verkehr gesperrt.“
- **Quelle:** https://www.stadt-koeln.de/politik-und-verwaltung/presse/mitteilungen/28780/index.html — Sammel-PM „Baustellen in den Stadtteilen“ vom Fr 13.11.2026 13:34 (dieselbe PM wie koeln-2026-103). SHA-256 `cbb44bb5fadba639e22e0d25d7d719e263b69f22900e9ad58abba726029f1828`.
- **Vorschlag Frage:** Beginnen die Arbeiten an der Brücke Gleueler Straße am 18.01.2027, und ist die Gleueler Straße bis einschließlich 18.04.2027 wieder für den Kfz-Verkehr freigegeben?
- **Übersetzung:** Aussage ohne Vorbehalt → `angekuendigt`, 1,00. 18.01.2027 + drei Monate = So 18.04.2027. Prüfung 19.04.2027. Ja bei Eintrag im Verkehrskalender, Meldung der Stadt oder datiertem Foto. Der Start gehört in die Frage, sonst wäre „keine Sperrung“ ein billiges Ja.
- **Schwäche:** Zwei Bedingungen in einer Frage. Brückenarbeiten mit Damm im See und mehrfachem Anheben sind anfällig für Verzug; die Frist ist eine Rechnung, keine Zahl aus der PM.
- **Einschätzung:** mittel bis stark. Beliebte Verbindung, Sperrung fällt auf, Stadt spricht ohne Vorbehalt.

### koeln-2026-105? — Marktstraße (Bayenthal): Nordseite bis Ende Oktober 2027

- **Zitat:** „Im Anschluss an die Fertigstellung der südseitigen Fahrbahn erfolgen ab April 2027 die Straßenbauarbeiten an der nordseitigen Fahrbahn der Marktstraße. Für diese erforderlichen Arbeiten sind rund sechs Monate vorgesehen.“
- **Quelle:** wie koeln-2026-104?.
- **Vorschlag Frage:** Sind die Straßenbauarbeiten an der nordseitigen Fahrbahn der Marktstraße in Köln-Bayenthal bis zum 31.10.2027 fertig?
- **Übersetzung:** „vorgesehen“ → `voraussichtlich`, 0,80. Ab April 2027 + rund sechs Monate → spätestens Ende Oktober 2027 (So 31.10.2027; Rechnung vom Monatsende aus, die mildere Lesart). Prüfung 01.11.2027.
- **Schwäche:** Verkettet mit koeln-2026-103 (Südseite bis 30.04.2027); verzögert sich die Südseite, ist hier fast sicher Nein. Teil der 3. Baustufe Nord-Süd-Stadtbahn.
- **Einschätzung:** mittel. Nur nehmen, wenn Felix verkettete Wetten will (wie Am Volkswald in KW 45).

### koeln-2026-106? — Friedenspark: Baumpflege bis 22.01.2027

- **Zitat:** „Das Amt für Landschaftspflege und Grünflächen lässt bis voraussichtlich Freitag, 22. Januar 2027, notwendige Baumpflegearbeiten im Friedenspark in der Neustadt Süd vornehmen.“
- **Quelle:** https://www.stadt-koeln.de/politik-und-verwaltung/presse/mitteilungen/28781/index.html — Sammel-PM „Ämter und Stadtbezirke“ vom Fr 13.11.2026 13:48. SHA-256 `ea378f542bd7689972200eb18a25260a6ea88b28e0558c2c03b4c7671cfb5b80`. Laut PM werden zehn ältere Bäume gefällt, die Freitreppe zum Rheinufer ist gesperrt.
- **Vorschlag Frage:** Sind die Baumpflegearbeiten im Friedenspark (Köln-Neustadt Süd) bis einschließlich 22.01.2027 abgeschlossen?
- **Übersetzung:** „voraussichtlich“ → `voraussichtlich`, 0,80. Prüfung 23.01.2027.
- **Schwäche:** Kleine Maßnahme; ein Abschluss wird kaum gemeldet, Beleg hängt an einem datierten Foto. Die Wiedereröffnung der Freitreppe ist nicht zugesagt.
- **Einschätzung:** schwach (gleiches Muster wie Baumpflege Südpark, KW 45 verworfen).

Geprüft und verworfen (Köln): Führerscheinstellen (= koeln-2026-099), Doppelhaushalt (= koeln-2026-100), Suchthilfezentrum (= koeln-2026-101), Museum Ludwig (= koeln-2026-102), Marktstraße Südseite (= koeln-2026-103), Feuerwehr-Drohne („Testbetrieb voraussichtlich bis Ende Januar 2027“, danach Auswertung mit offenem Ergebnis; kein prüfbares Ziel), StEK Wohnen (Beteiligung, kein Termin), Inklusionsbericht (Bilanz), Berufskolleg-Messe 25./26.11., Rugby und Sporttermine, Elfter im Elften (Bilanz), Wahl der Seniorenvertretung (Frist für Wählende), Brüssel-Reise 17.11. (Termin, 2 Tage), Konrad-Adenauer-Wettbewerb, Lesungen und Ausstellung bis 18.12. (Veranstaltungen).

---

## Essen (2)

### essen-2026-053? — Frohnhausen: Kerckhoffstraße bis 9. Dezember

- **Zitat:** „Wegen Arbeiten der Stadt Essen an den Versorgungsleitungen ist die Kerckhoffstraße in Frohnhausen zwischen Diergardtstraße und Martin-Luther-Straße ab heute (09.11.) nur eingeschränkt befahrbar.“ Und: „Die Arbeiten dauern voraussichtlich bis zum 9. Dezember.“
- **Quelle:** https://www.essen.de/meldungen/pressemeldung_1608463.de.html — PM vom Mo 09.11.2026. SHA-256 `21ac69ef77c7c85ef97e7a47d6eeeebe08bfb298085e684e27cdea1b9023941e`.
- **Vorschlag Frage:** Ist die Fahrspursperrung auf der Kerckhoffstraße (Frohnhausen) zwischen Diergardtstraße und Martin-Luther-Straße bis einschließlich 09.12.2026 aufgehoben?
- **Übersetzung:** „voraussichtlich“ → `voraussichtlich`, 0,80. Prüfung 10.12.2026.
- **Schwäche:** Kurzbaustelle (30 Tage), Beleg hängt an den Verkehrshinweisen der Stadt oder einem Foto.
- **Einschätzung:** schwach bis mittel (gleiches Muster wie die Dortmunder Kurzbaustellen im Buch).

### essen-2026-054? — Sportstätten-Mängelmelder: E-Mail-Postfach zum 31.12. eingestellt

- **Zitat:** „Im Zuge der vollständigen Umstellung wird das bisherige zentrale E-Mail-Postfach für Mängelmeldungen ( maengelmelder.sport@sbe.essen.de ) zum 31. Dezember 2026 eingestellt.“ Und: „Ab dem 1. Januar 2027 erfolgt die Meldung von Schäden und Mängeln in den städtischen Sportstätten ausschließlich über das QR-Code-basierte Meldeverfahren.“
- **Quelle:** https://www.essen.de/meldungen/pressemeldung_1608876.de.html — PM vom Fr 13.11.2026. SHA-256 `715d409d1d6cf1c38b2add5b697ce9d1f007d95106a74ddbd86b3dfe0d25dfdd`.
- **Vorschlag Frage:** Nennt die Stadt Essen am 02.01.2027 auf ihren Seiten zum Sportstätten-Mängelmelder kein E-Mail-Postfach mehr für Mängelmeldungen, sondern nur noch das QR-Code-Verfahren?
- **Übersetzung:** Aussage ohne Vorbehalt → `angekuendigt`, 1,00. Prüfung 02.01.2027.
- **Schwäche:** Ob ein Postfach „eingestellt“ ist, lässt sich öffentlich nur über die Webseite belegen; eine Test-Mail wäre kein öffentlicher Beleg. Die Frage misst darum die Webseite, das ist schwächer als die PM.
- **Einschätzung:** schwach. Nur nehmen, wenn Felix Verwaltungs-Umstellungen im Buch will.

Geprüft und verworfen (Essen): Bürgeramt Borbeck (= essen-2026-051), Grugapark IGA-Lernorte und Schaubaustelle (= essen-2026-052), Hatzper Straße 19.–23.11., Schönebecker Straße 16.–20.11., CITYBAHN-Unterführung (drei Nächte), CITYBAHN-Fällungen Haus-Berge-Straße (zwei Wochen; Neupflanzung „können voraussichtlich … ab Anfang 2027“ ist keine Zusage), Paulinenstraße bis 15.11. und Bredeneyer Straße 10./11.11. (vorbei), Gefahrenbäume nachts 16./17.11. und 04./05.12. (Einzelnächte), Gesamtschule im Park (Neubau ohne Termin), Evonik (Investition eines Unternehmens), Kitalotsen (dreimonatiger Pilot ohne Enddatum), Kälteschutz, Weihnachtsmarktfinder, VHS- und Bibliotheksmeldungen.

---

## Kurzbilanz KW 46

| Stadt | Kandidaten | davon Zitat geprüft |
|---|---|---|
| Köln | 3 (5 weitere schon im Buch: koeln-099 bis -103) | 3 |
| Bonn | nicht prüfbar, gesperrt | – |
| Düsseldorf | nicht prüfbar, gesperrt | – |
| Essen | 2 (2 weitere schon im Buch: essen-051, -052) | 2 |
| Dortmund | 7 + 1 Vermerk (8 weitere schon im Buch: dortmund-034 bis -041) | 7 + 1 |

Stärkster Kandidat: **dortmund-2026-042?** (Ratsbeschluss Haushalt 2027 bis 28.02.2027; die Stadt nennt selbst die drohende Haushaltssicherung als Unsicherheit). Danach **koeln-2026-104?** (Brücke Gleueler Straße, Sperrung 18.01.–18.04.2027 ohne Vorbehalt) und **dortmund-2026-043?** (Gerhart-Hauptmann-Grundschule fertig bis 30.06.2030, Ratsbeschluss liegt vor).
