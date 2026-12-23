# festgehalten-Format v1 — Spezifikation

Stand 30.08.2026 (§0–7 vom 28.08.; §8 beschlossen 29./30.08.; bis 29.08. „Wettbuch-Format" genannt). Dieses Dokument
beschreibt, wie ein Wettbuch auf der Platte aussieht, wie Einträge aufgelöst und
bewertet werden und was der Generator daraus macht. Wer diese Regeln einhält, führt
ein Wettbuch — ohne Erlaubnis, ohne Plattform, ohne den Autor zu fragen.

## 0. Was ein Wettbuch ist

Eine öffentliche, datierte, unveränderliche Sammlung von Zukunftsaussagen, ergänzt um
die Auflösung nach Ablauf und eine Bewertung. Es hat einen **Halter** (wer es führt).
Es hat keinen Betreiber: Es gibt keine zentrale Stelle, der alle Bücher gehören.

Ein Wettbuch ist ein Ordner. Darin: eine Datei pro Wette, eine `BUCH.md` mit
Metadaten, optional Unterordner je Institution. Aus dem Ordner erzeugt der Generator
eine statische Seite. Der Ordner liegt idealerweise in einem Git-Repository, weil der
Commit-Hash der billigste unveränderliche Zeitstempel ist, den es gibt.

## 1. Eine Wette ist eine Datei

Eine Markdown-Datei mit YAML-Kopf. Der Kopf trägt, was die Maschine braucht. Der Text
darunter trägt, was Menschen lesen: Zitat im Kontext, Übersetzung, Begründungen,
Vermerke. Dateiname: `<id>.md`.

```markdown
---
id: koeln-2025-011
institution: Stadt Köln
gesagt_von: Stadtdirektorin Andrea Blome
gesagt_am: 2025-10-01
quelle: https://www.stadt-koeln.de/politik-und-verwaltung/presse/mitteilungen/27942/index.html
zitat: "Das Opernhaus wird Ende Oktober fertig, Ende November folgt dann das Schauspiel …"
frage: Ist das Opernhaus am 31.10.2025 baulich fertiggestellt?
typ: ja_nein
pruefung_am: 2025-11-01
prognosen:
  - von: Stadt Köln
    wert: 1.00
    hinterlegt_am: 2025-10-01
    art: angekuendigt
  - von: Computer
    wert: 0.35
    hinterlegt_am: 2026-08-28
    art: geschaetzt
ausgang: null
aufgeloest_am: null
beleg_ausgang: null
vermerke: []
---

## Kontext
Pressemitteilung zur Bühnen-Sanierung, 01.10.2025. Die Aussage nennt drei Termine;
diese Wette betrifft nur das Opernhaus. Schauspiel und Kleines Haus sind eigene Wetten
(koeln-2025-012, -013).

## Übersetzung
„wird Ende Oktober fertig" → Ja/Nein am 31.10.2025. „Baulich fertiggestellt" nach dem
Sprachgebrauch der Stadt selbst (Mitteilung vom 29.08.2024: „bauliche Fertigstellung"
≠ Spielbetrieb).

## Begründung Computer
…
```

### 1.1 Pflichtfelder

| Feld | Typ | Bedeutung |
|---|---|---|
| `id` | Text | eindeutig im Buch; nur Kleinbuchstaben, Ziffern, Bindestrich; Empfehlung `<institution-kurz>-<jahr>-<lfd>` |
| `institution` | Text | die Stelle, deren Aussage gemessen wird |
| `gesagt_von` | Text | Person oder Organ, das die Aussage gemacht hat |
| `gesagt_am` | Datum | wann die Aussage gemacht wurde (Datum der Quelle) |
| `quelle` | URL | öffentliche Quelle der Aussage; ohne Quelle keine Wette |
| `zitat` | Text | wörtlich, gekürzt mit … ; keine Paraphrase |
| `frage` | Text | die aufgelöste Form: eine Ja/Nein-Frage oder eine Zahl-Frage mit Einheit |
| `typ` | `ja_nein` \| `punkt` | Auflösungsart |
| `pruefung_am` | Datum | frühester Tag, an dem aufgelöst werden darf |
| `prognosen` | Liste | mindestens ein Eintrag; siehe 1.2 |
| `ausgang` | `null` \| `0` \| `1` \| Zahl \| `verfallen` \| `strittig` | leer bis zur Auflösung |
| `aufgeloest_am` | `null` \| Datum | |
| `beleg_ausgang` | `null` \| URL | Pflicht, sobald `ausgang` 0/1/Zahl ist |
| `vermerke` | Liste von `{am, text}` | Änderungswünsche, Streit, Hinweise — nie Änderungen |

Optionale Felder: `einheit` (bei `punkt`, z. B. `Mio EUR`), `toleranz` (bei `punkt`,
z. B. `0.10` = ±10 % für die Nebenfrage „innerhalb Korridor"), `verfall_am` (Datum,
ab dem eine unaufgelöste Wette als verfallen gilt; Standard: `pruefung_am` + 2 Jahre),
`ersetzt_durch` (id), `tags`, `herkunft` (`zitiert` | `hinterlegt`, Standard `zitiert`; siehe §8.4).

`person` (seit 16.11.2026, Beschluss Hüter): `{name, amt}` der Amtsperson (Bürgermeister u. ä.), die
**selbst spricht oder wörtlich zitiert wird**. Nur Aussagen im Amt. Wird die Person bloß erwähnt (z. B.
„Stadt X“ oder ein Gremium mit ihr), bleibt das Feld weg. Der Generator baut daraus je Person eine Seite
(`person/<name>.html`: Zusagen, gehalten = Ja/Nein mit Beleg auf Ja, gebrochen = auf Nein, offen,
sonstige) und verweist von der Buchseite darauf. Bei einem Amtswechsel bleibt die Seite, sie hängt am
Namen, nicht am Amt. Kein Urteil über die Person, nur Zählung ihrer eigenen Worte.
Ist die Person nicht mehr im Amt, kommen `amt_bis` (Datum, letzter Amtstag) und `amt_bis_beleg` (Link)
dazu (seit 20.11.2026, Frage 750); die Seite zeigt dann „Oberbürgermeisterin (bis 31.10.2025)“ mit dem
Beleg. Ohne Beleg kein `amt_bis`; der Prüfer lehnt eins ohne das andere ab.
Alte Wetten, deren Kopf nach §1.3.3 eingefroren ist, bekommen das Feld **nicht** nachträglich. Sie werden
über die Datei `PERSONEN.yaml` im Buch-Ordner zugeordnet (`zuordnungen:` Liste von `{id, name, amt,
zugeordnet_am}`); die Zuordnung ist selbst datiert und im Git nachlesbar. Eine Wette steht entweder im
Kopf oder in der Datei, nie in beiden.

### 1.2 Prognosen

Jede Prognose hat `von`, `wert`, `hinterlegt_am`, `art`.

- `wert` bei `ja_nein`: Wahrscheinlichkeit 0,00–1,00. Bei `punkt`: Zahl in `einheit`.
- `art`:
  - `angekuendigt` — die Institution hat es ohne Vorbehalt gesagt. `wert` ist dann
    **1,00** (bzw. bei `punkt` die genannte Zahl). Wer „wird fertig" sagt, hat 100 %
    gesagt.
  - `voraussichtlich` — die Aussage trug einen Vorbehalt („voraussichtlich",
    „geplant", „soll"). `wert` **0,80**. Die Übersetzungsregel steht im Textteil.
  - `geschaetzt` — eine Seite hat aktiv eine Zahl hinterlegt (Computer, Halter,
    Dritte).
- Die Institution steht immer als erste Prognose. Sie hat nicht gewettet — sie hat
  gesprochen. Das Buch nimmt sie beim Wort.

### 1.3 Regeln für Einträge

1. **Ohne Quelle keine Wette.** `quelle` muss öffentlich erreichbar sein. Archiv-Link
   (Wayback) zusätzlich empfohlen.
2. **Gleichzeitig hinterlegen.** Sehen sich zwei Schätzende gegenseitig, wird das im
   Vermerk festgehalten.
3. **Nichts wird geändert.** Ein Eintrag, der einmal committet ist, bekommt nur noch
   `ausgang`, `aufgeloest_am`, `beleg_ausgang` und `vermerke`. Alles andere ist
   eingefroren. Korrektur eines Tippfehlers im Kopf: neuer Eintrag mit Verweis, alter
   bleibt mit `ersetzt_durch`.
4. **Frist + Menge wird übersetzt**, nicht als eigener Typ geführt: „bis 2026 2.000
   Plätze" → `ja_nein` „Plätze am 31.12.2026 ≥ 2.000?" oder `punkt` „Plätze am
   31.12.2026?". Die Übersetzung steht im Abschnitt „Übersetzung" des Textteils.
   Beides anlegen ist erlaubt (zwei Wetten, zwei ids).
5. **Zurückgezogene Aussagen bleiben.** Sagt die Institution später etwas anderes, ist
   das eine neue Wette, keine Korrektur. Beide werden aufgelöst.
6. **Nichts wird still gelöscht** (seit 20.11.2026, Beschluss Felix Frage 761). Ziehen wir eine
   Wette selbst zurück (Quelle trägt sie nicht, Fehler beim Anlegen), bleibt die Datei stehen und
   bekommt im Kopf `zurueckgezogen: {am: Datum, grund: Text}`. Das ist neben §1.3.3 das einzige Feld,
   das nach dem Commit noch dazukommen darf. Die Seite zeigt „von uns zurückgezogen am …, weil …“;
   die Wette wird nicht aufgelöst (`ausgang: null`) und nicht gewertet. Der pre-commit-Hook
   (`werkzeuge/loeschsperre.py --staged`) lehnt Commits ab, die eine Wettdatei entfernen.

## 2. Auflösung

1. **Beleg-Pflicht.** `ausgang` darf nur auf 0/1/Zahl gesetzt werden, wenn
   `beleg_ausgang` eine öffentliche Quelle nennt, aus der der Ausgang hervorgeht. Der
   Generator lehnt Einträge mit Ausgang ohne Beleg ab (Fehler, kein Warnhinweis).
2. **Teilerfüllung ist Nein.** Bei `ja_nein` gilt die Frage wörtlich. Fertig am
   15.11. statt 31.10. → `0`, Vermerk „16 Tage später". Wer Milde will, stellt die
   Frage vorher weicher.
3. **Verfall.** Ist nach `verfall_am` kein Beleg auffindbar, wird `ausgang: verfallen`
   gesetzt, mit Vermerk, was gesucht wurde. Verfallene Wetten zählen nicht in die
   Trefferquote, aber in die Rechenschaft (3.3).
4. **Streit.** Wer den Ausgang bestreitet, bekommt einen Vermerk mit seiner Sicht und
   Quelle. Der Ausgang bleibt, wie belegt. Bei zwei gleichwertigen, widersprechenden
   Belegen: `ausgang: strittig`, zählt wie verfallen.
5. **Nicht vor `pruefung_am`.** Auch wenn das Ergebnis früher bekannt ist.
6. **Baustellen-Wetten: amtliche Liste am Stichtag** (seit 20.11.2026, Beschluss Felix
   Frage 748). Fragt eine Wette, ob eine Baustelle zu einem Datum fertig ist, wird am
   Stichtag einmal die amtliche Baustellen- bzw. Verkehrsmeldungsliste der Institution
   archiviert (Webarchiv + lokale Kopie mit SHA-256). Sie zählt als Beleg: Steht die
   Baustelle dort noch drin, ist der Ausgang `0` (Nein). Fehlt sie, gilt die übrige
   Beleglage.

## 3. Bewertung

### 3.1 Ja/Nein — Brier-Score

`brier = (wert − ausgang)²`, ausgang ∈ {0, 1}. Kleiner ist besser. 0,25 ist der Wert
von „50 %, keine Ahnung". Eine `angekuendigt`-Prognose, die eintritt: 0,00; die nicht
eintritt: 1,00.

### 3.2 Punkt — Abstand

`abstand = |wert − ausgang|` in `einheit`. Verglichen wird nur zwischen Prognosen
derselben Wette: „näher dran" gewinnt. Ist `toleranz` gesetzt, entsteht zusätzlich die
Ja/Nein-Nebenfrage „Institution innerhalb ±toleranz?", für die Schätzende eine
Wahrscheinlichkeit hinterlegen können — damit auch hier ein Brier-Wert entsteht.
Bei gleichem Abstand gewinnt niemand; die Wette zählt für alle Beteiligten als
gewertet.

### 3.3 Je Prognostizierendem (Institution, Computer, Halter, …)

- **Trefferquote** = Mittelwert der Brier-Werte aller aufgelösten `ja_nein`-Wetten.
- **Näher dran** = „x von y" über alle aufgelösten `punkt`-Wetten mit ≥2 Prognosen.
- **Rechenschaft** = Anzahl verfallener/strittiger Wetten, bei denen dieser
  Prognostizierende die Institution war — neben der Anzahl Wetten insgesamt. Eine
  Institution, die nichts Prüfbares sagt, hat leere Trefferquote und volle
  Rechenschaftsspalte.

### 3.4 Rangliste

- Sortiert nach Trefferquote, aufsteigend.
- **Ein Rang erst ab 10 aufgelösten `ja_nein`-Wetten.** Darunter erscheint der
  Eintrag ohne Platz: „7 von 10 — noch kein Rang", Schnitt sichtbar.
- Ja/Nein und Punkt werden nicht verrechnet; Punkt steht als eigene Spalte.
- **Der Computer steht in derselben Liste**, mit denselben Regeln. Kein Sonderstatus.
- Ein Prognostizierender ist innerhalb eines Buchs derselbe, wenn `von` gleich ist.
  Ein Verzeichnis über Bücher hinweg ist nicht Teil von v1.

## 4. Das Buch

`BUCH.md` im Wurzelordner, YAML-Kopf:

```yaml
---
titel: Köln gegen Köln
halter: Felix Lind
kontakt: https://…
seit: 2026-08-28
lizenz: CC0
format: v1
---
```

Darunter frei: Worum es geht, wie ausgewählt wird, wie man Fehler meldet.

Optional `sprache: de` oder `sprache: en` (Standard `de`): Sprache der Seite um das Buch herum
(Beschriftungen, Datum, Dezimalzeichen, Feed). Feldnamen und feste Werte in den Dateien
(`angekuendigt`, `ja_nein` …) bleiben deutsch, weil sie Teil von v1 sind; nur die Anzeige wechselt.
Zahlen in den Dateien ohne Tausendertrennzeichen schreiben (`1000`, nicht `1,000`).

Der Halter verpflichtet sich zu nichts außer den Regeln in diesem Dokument. Er wählt
die Behauptungen aus; deshalb steht sein Name dran, und deshalb darf jede Institution
ihr eigenes Buch führen, das dieselben Regeln nutzt.

## 5. Der Generator (Referenz-Implementierung)

Ein Programm, das aus einem Buch-Ordner eine statische Seite baut. Anforderungen:

1. Liest alle `*.md` mit YAML-Kopf (außer `BUCH.md`), validiert gegen Abschnitt 1
   (Pflichtfelder, Typen, Beleg-Pflicht bei Auflösung, `pruefung_am` ≤
   `aufgeloest_am`, eindeutige ids). Fehler → Abbruch mit Dateiname und Feld.
2. Berechnet 3.1–3.4.
3. Erzeugt: Startseite (Rangliste, Rechenschaft), eine Seite je Institution (alle
   Wetten), eine Seite je Wette (Kopf lesbar + Textteil), ein `wettbuch.json` mit
   allen Einträgen für Maschinen.
4. Keine Datenbank, kein Server, keine externen Dienste zur Laufzeit. Ergebnis ist
   ein Ordner mit HTML, hostbar auf GitHub Pages oder jedem Webspace.
5. Reproduzierbar: Derselbe Ordner erzeugt dieselbe Seite. Kein Datum „heute" im
   Output außer dem Build-Zeitstempel im Footer.

Sprache der Referenz-Implementierung: Python 3, keine Abhängigkeiten außer
`pyyaml` und `markdown`. Andere Implementierungen sind ausdrücklich erwünscht; das
Format ist die Vereinbarung, nicht der Code.

Die Referenz-Implementierung kann mit `alle` mehrere Bücher aus einem Ordner bauen
und eine Übersicht erzeugen; die Übersicht ist kein Verzeichnis im Sinne von §6, nur
eine lokale Liste.

## 6. Was v1 nicht tut

- Kein Verzeichnis aller Wettbücher. (Später: eine Datei, die Bücher auflistet — auch
  nur ein Format.)
- Keine Prognosen mit Verteilungen oder Intervallen. Punkt + Toleranz reicht.
- Keine Gewichtung nach Wichtigkeit der Wette. Alle zählen gleich.
- Keine Identitätsprüfung der Schätzenden. Wer im Buch steht, steht drin, weil der
  Halter ihn eingetragen hat.
- Keine automatische Auflösung. Jeder Ausgang wird von Hand belegt.
- Die Nebenfrage aus §3.2 („Institution innerhalb ±toleranz?") wird nicht automatisch
  berechnet; `toleranz` wird gelesen und angezeigt, mehr nicht.
- Kein „zählt nicht"-Kennzeichen für Prognosen, die nach dem Ereignis hinterlegt
  wurden; das steht nur im Vermerk.

## 7. Versionierung

Dieses Dokument ist v1. Änderungen, die bestehende Einträge ungültig machen, ergeben
v2. Ein Buch nennt in `BUCH.md`, welcher Version es folgt. Wer ändern darf und wie,
steht in §8.

## 8. Verfassung — wer das Format ändern darf

Beschlossen von Felix Lind mit Claude, 29.–31.08.2026. Wer das Format definiert,
entscheidet, was „belegt" heißt: was als Behauptung zählt (§1), was als Beleg zählt
(§2), wie gezählt wird (§3). Wer eines davon ändert, ändert, wer oben steht. Diese
Macht ist da; hier steht, wen sie bindet.

**Präambel.** Ein Buch, das alle führt, ist Macht, nicht Geltung. Bücher vor Ort
wählen anders, wissen mehr, können sich widersprechen — und die Divergenz zeigt, wo
das Urteil weich ist. Ein Buch bindet nur, wenn es nicht als Fremdurteil abweisbar
ist. Deshalb sorgt dieses Format dafür, dass jede Stadt, jeder Verband, jeder Verein
ein Buch haben *kann*; es sorgt nicht dafür, dass einer alle führt.

### 8.1 Begriffe

- **Gemessener**: wer im Namen anderer öffentlich Zukunft behauptet — Institution,
  Gremium, Amt, Vorstand (auch Vereine). Gezählt wird die Rolle, nicht die Person.
  Gegen seinen Willen gemessen wird nur, wer im Namen anderer spricht; freiwillig kann
  sich jeder messen lassen, auch eine Einzelperson (`herkunft: hinterlegt`).
- **Halter**: wer ein Buch führt (Ordner, Auswahl, Übersetzung, Belege, Hosting, Name
  in `BUCH.md`). Halter wird man durch Einhalten von §0–7; niemand entscheidet darüber.
- **Anerkannter Halter**: ein Halter, dessen Buch fünf Dinge von außen prüfbar erfüllt:
  (1) jede Quelle enthält das wörtliche Zitat; (2) jeder Beleg trägt den Ausgang;
  (3) die Auswahlregel steht in `BUCH.md`; (4) öffentliche Git-Historie; (5) Erklärung
  in `BUCH.md`: „Geld vom Gemessenen nur für Eintritt, ausgewiesen" (8.4). Anerkennung
  ist Form, nicht Trefferquote. Nur anerkannte Bücher tragen den Namen „festgehalten"
  und stehen in der Übersicht; nur anerkannte Halter stimmen (8.3, 8.6).
- **Hüter**: Felix Lind. Hält Name, Referenz-Implementierung und dieses Dokument.
  Ein Nachfolger wird vorab hinterlegt, nicht erst bei Ausfall — heute offen, Frist
  31.12.2026.
- **Unabhängig**: nicht der Hüter, nicht vom Hüter bezahlt.

### 8.2 Was sich nicht ändert

Nie rückwirkend: Ein Buch, das v1 nennt, bleibt v1; alte Einträge werden nicht
umgerechnet. Eine gewonnene Wette gibt kein Recht, Regeln zu ändern.

### 8.3 Änderungen

1. Vorschlagen darf nur ein anerkannter Halter, dessen Buch seit mindestens einem Jahr
   öffentlich geführt wird und mindestens 10 belegt aufgelöste Wetten enthält, die vor
   ihrem Prüfdatum eingetragen waren. (Rückwirkend aufgelöste Wetten zählen hier nicht:
   Eintragen nach dem Termin ist Fleiß, keine Bindung.)
2. Die Begründung muss selbst eine prüfbare Behauptung sein (was soll nach der
   Änderung anders sein, woran erkennt man es).
3. 30 Tage Einspruch, öffentlich.
4. Befangen ist, wessen eigener Rang als Gemessener in einem anerkannten Buch sich
   durch die Änderung um mindestens einen Platz verbessern würde — nachgerechnet auf
   dem bestehenden Buch, vor der Abstimmung veröffentlicht. Befangene stimmen nicht mit.
5. Bis vier anerkannte unabhängige Halter: der Hüter entscheidet. Ab fünf: Mehrheit
   der anerkannten Halter *und* der Hüter (Veto). Stimme bei Gleichstand: Hüter.
6. Jede Änderung ist datiert, begründet und im Git dieses Dokuments nachlesbar.

### 8.4 Geld

- Der Stempel ist kostenlos. Die Arbeit kostet.
- Zwei Häuser: Format, Name, Referenz-Implementierung, anerkannte Bücher und die
  Hüterschaft gehören einem gemeinnützigen Träger. Dienste um das Format (Doorway:
  hinterlegte Einträge, Leser-Zugänge) sind rechtlich getrennt und lizenzieren nur;
  Name und Format wandern nicht mit.
- Einnahmen des gemeinnützigen Hauses: Leser (Stiftungen, Rechnungshöfe, GPA,
  Fördergeber, Banken und Ratings, Medien, Fraktionen), Halter (Audit, Hosting — nur
  zu veröffentlichtem Festpreis), Paper und Vorträge, Stiftungsgeld für die Hüterschaft.
- Geld vom Gemessenen ist erlaubt **nur für den Eintritt**: Ein Eintrag trägt
  `herkunft: zitiert` (Halter hat ihn aus öffentlicher Rede geholt; Standard) oder
  `herkunft: hinterlegt` (der Gemessene hat ihn selbst eingereicht, ggf. bezahlt, zu
  veröffentlichtem Festpreis). Beide werden gleich gezählt. Geld kauft nie den
  Austritt, die Übersetzung oder das Urteil. Kein anerkanntes Buch darf mehr als ein
  Drittel seiner Einnahmen von Gemessenen haben.
- Ein Auftrag des Gemessenen, eigene Behauptungen hinterlegen zu lassen, ist erlaubt —
  zum veröffentlichten Festpreis je Eintrag, ohne Bedingungen. Verboten sind Zahlungen
  des Gemessenen, die an Auswahl, Übersetzung, Urteil oder Darstellung geknüpft sind
  oder zitierte Einträge verdrängen (Sponsoring, Exklusivität, Stelle in einer
  gemessenen Verwaltung).

### 8.5 Abzweigen und Bleiben

- Jeder darf das Format abzweigen. Den Namen „festgehalten" trägt nur, was das Format
  unverändert einhält (8.1, fünf Prüfpunkte) — der Inhalt ist frei.
- Gemessene können nicht gehen: Wer öffentlich gesprochen hat, steht drin. Einträge sind
  Zitate öffentlicher Äußerungen mit Quelle; ein Gemessener kann Korrektur eines
  falschen Zitats verlangen, nicht Löschung.

### 8.6 Der Hüter

- Bleibt. Verliert ab fünf anerkannten unabhängigen Haltern die Alleinentscheidung
  (8.3.5), behält Name, Referenz-Implementierung, Stimme bei Gleichstand, Veto.
- Ersetzbar nur bei Ausfall — 90 Tage keine Antwort; die Referenz-Implementierung baut
  nicht und wird nicht repariert; Geld vom Gemessenen außerhalb 8.4 — durch zwei
  Drittel der anerkannten Halter. Dann übernimmt der hinterlegte Nachfolger.
- Führt Bücher, solange niemand anderes eins führt. Darf nicht verhindern, dass andere
  eins führen, und zeigt ein anerkanntes Gegenbuch zu einem eigenen in der Übersicht
  gleichrangig.

### 8.7 Anerkennung und Entzug

Anerkennung prüft heute der Hüter; ab fünf anerkannten Haltern prüfen die Halter
einander, nie das eigene Buch. Entzug nur begründet, öffentlich, mit Einträgen als
Beleg. Böswilligkeit wird nicht durch Torwächter gefangen, sondern durch
Nachprüfbarkeit — und durch Gegenbücher („Köln über Köln" neben „Köln gegen Köln").
