"""Personen-Bilanz (GB1, Felix 16.11.2026): Zusagen einer Amtsperson, die selbst spricht oder zitiert wird.

Zuordnung kommt aus dem optionalen Kopffeld `person` (neue Wetten) oder aus `PERSONEN.yaml` im Buch
(alte Wetten, deren Kopf nach FORMAT.md §1.3.3 eingefroren ist). Gezählt wird nur, was die Wetten sagen;
kein Urteil über die Person."""
from __future__ import annotations



def person_von(w: dict) -> dict | None:
    p = w.get("person") or w.get("_person")
    return p if isinstance(p, dict) and p.get("name") else None


def _art(w: dict) -> str:
    status = w["_bewertung"]["status"]
    if status == "offen":
        return "offen"
    if status == "aufgeloest" and w["typ"] == "ja_nein":
        return "gehalten" if w["ausgang"] == 1 else "gebrochen"
    return "sonstige"


def sammeln(wetten: list[dict]) -> list[dict]:
    """Je Person: Ämter, Zählung, Wetten. Sortiert nach aufgelösten Ja/Nein-Zusagen, dann Name."""
    from .seiten import slug  # spät, weil seiten dieses Modul importiert
    nach_name: dict[str, dict] = {}
    for w in wetten:
        p = person_von(w)
        if p is None:
            continue
        name = str(p["name"]).strip()
        e = nach_name.setdefault(name, {
            "name": name, "slug": slug(name), "aemter": set(), "wetten": [],
            "zusagen": 0, "gehalten": 0, "gebrochen": 0, "offen": 0, "sonstige": 0, "amt_bis": {}})
        amt = str(p.get("amt", "")).strip()
        e["aemter"].add(amt)
        if amt and p.get("amt_bis"):
            e["amt_bis"].setdefault(amt, {"bis": p["amt_bis"], "beleg": p.get("amt_bis_beleg")})
        e["wetten"].append(w)
        e["zusagen"] += 1
        e[_art(w)] += 1
    liste = []
    for e in nach_name.values():
        e["aemter"] = sorted(a for a in e["aemter"] if a)
        liste.append(e)
    return sorted(liste, key=lambda e: (-(e["gehalten"] + e["gebrochen"]), e["name"]))
