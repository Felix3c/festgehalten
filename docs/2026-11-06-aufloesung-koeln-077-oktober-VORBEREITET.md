# Auflösung vorbereitet: koeln-2026-077 (Wartezeit Oktober 2026)

Stand 06.11.2026 ~21:45, Dauerlauf (Claude). Wettdatei nur um einen Vermerk ergänzt, nicht aufgelöst.

## Ergebnis

`python recherche/koeln-wartezeit/auswerten.py --quelle anzeige --monat 2026-10`:
7 Messtage, 81 gezählte Werte (9 Zentren x 9 Slots), Mittel aller Zentren **30,0 Minuten**, Planwert 20,0.
Nicht gezählt: 9 Zeilen ohne Rohkopie (05.10. 08:12), 27 Zeilen Ruhetag 12.10. (alle Zentren 0),
54 Zeilen später im selben Slot.

| Zentrum | Mittel | Max |
|---|---|---|
| Chorweiler | 20,9 | 43 |
| Ehrenfeld | 28,8 | 102 |
| Innenstadt | 31,4 | 68 |
| Kalk | 24,6 | 82 |
| Lindenthal | 57,4 | 143 |
| Mülheim | 28,7 | 58 |
| Nippes | 22,4 | 52 |
| Porz | 30,7 | 57 |
| Rodenkirchen | 25,6 | 51 |

Gegenprobe nur mit Abrufen, die eine eigene Wayback-Kopie der Anzeige-Datei haben (Laptop-Reihe):
07.10. 27,8 / 14.10. 75,6 / 19.10. 39,1 und 20,7 / 21.10. 31,7 / 28.10. 24,9, Mittel rund 36,6.
Jede Lesart liegt über 20,0 → **Nein (0)**.

## Was fehlt

- `beleg_ausgang` muss eine öffentliche URL sein (FORMAT §2.1). Die Laptop-Reihe `messwerte-anzeige.csv`
  ist lokal (nicht gepusht); öffentlich ist schon `messwerte-anzeige-github.csv` auf origin/master.
  Vorschlag: nach dem nächsten Push die GitHub-Adresse von `recherche/koeln-wartezeit/` als Beleg,
  im Vermerk die sechs Wayback-Adressen der Abrufe.
- Wette 9 im privaten Wettbuch hängt an derselben Reihe; Auflösung dort macht Felix.

## Wenn Felix ja sagt

`ausgang: 0`, `aufgeloest_am: <Tag>`, `beleg_ausgang: <öffentliche Adresse>`, Vermerk „Aufgelöst durch Claude
für den Halter“ mit den Zahlen oben; Generator und Tests laufen lassen; lokal committen, Push nur nach steht.
