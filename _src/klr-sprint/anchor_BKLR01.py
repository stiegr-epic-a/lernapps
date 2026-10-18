#!/usr/bin/env python3
"""Ordnet jeder BKLR01-Frage die Stelle(n) in der Lernfassung zu.

Die Zuordnung ist von Hand nach Frage, Antwort/Erklärung und Blocktext gewählt
(keine Stichwortsuche). Erste ID = Hauptstelle.
Ausgabe: patch_anchor_BKLR01.json, anchor_notes_BKLR01.md
"""
import json
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))

ANCHOR = {
    # ---------------- Lektion 1 ----------------
    "K1-L1-001": ["A1-008"],                       # Gläubiger: Rückzahlung
    "K1-L1-002": ["A1-010", "A1-011"],             # Wiederbeschaffungswert
    "K1-L1-003": ["A1-008", "A1-003"],             # 3 Normen + 3 Ziele
    "K1-L1-004": ["A1-004"],                       # Definition Däumler/Grabe
    "K1-L1-005": ["A1-003"],                       # Managementsystem
    "K1-L1-006": ["A1-003"],                       # Ziele: Kapitalfreisetzung kein Ziel
    "K1-L1-007": ["A1-008"],                       # Jahresabschluss
    "K1-L1-008": ["A1-008", "A1-012"],             # Funktionen ext. RW + KLR
    "K1-L1-009": ["A1-004"],                       # Definition
    "K1-L1-010": ["A1-003"],                       # Liquidität
    "K1-L1-011": ["A1-003"],                       # strategisch/operativ
    "K1-L1-012": ["A1-006"],                       # interne Adressaten
    "K1-L1-013": ["A1-008"],                       # Eigentümer: Rentabilität
    "K1-L1-014": ["A1-008"],                       # Jahresüberschuss
    "K1-L1-015": ["A1-010", "A1-011"],             # internes RW: keine Vorschriften
    "K1-L1-016": ["A1-010", "A1-011"],             # Kapitalerhaltung
    "K1-L1-017": ["A1-012", "A1-008"],             # Funktionen KLR vs. Steuerbemessung
    "K1-L1-018": ["A1-010"],                       # pagatorisch
    "K1-L1-019": ["A1-003"],                       # Liquidität, Nachhaltigkeit
    "K1-L1-020": ["A1-011"],                       # Tabelle ext./int.
    "K1-L1-021": ["A1-012", "A1-008", "A1-010"],   # 4 Funktionen + nur Vorgeschriebenes
    # ---------------- Lektion 2 ----------------
    "K1-L2-001": ["A2-007", "A2-008"],             # Zweck- vs. neutraler Aufwand
    "K1-L2-002": ["A2-003"],                       # Ebene 1
    "K1-L2-003": ["A2-012"],                       # Kostenfunktion
    "K1-L2-004": ["A2-006", "A2-005"],             # Firmenwagen auf Rechnung
    "K1-L2-005": ["A2-005", "A2-003", "A2-008"],   # 8 Abgrenzungsbeispiele (Einnahmeseite)
    "K1-L2-006": ["A2-003"],                       # Geldvermögen
    "K1-L2-007": ["A2-003"],                       # Ebene 2 Begriffspaar
    "K1-L2-008": ["A2-005"],                       # Tilgung Verbindlichkeit
    "K1-L2-009": ["A2-005"],                       # Zielkauf
    "K1-L2-010": ["A2-006", "A2-005"],             # Fahrzeugkauf 50.000
    "K1-L2-011": ["A2-005"],                       # Verbrauch früher beschaffter Rohstoffe
    "K1-L2-012": ["A2-004"],                       # Kostenbegriff
    "K1-L2-013": ["A2-007"],                       # Abgrenzungskriterien
    "K1-L2-014": ["A2-008", "A2-007"],             # Gewerbesteuernachzahlung
    "K1-L2-015": ["A2-009"],                       # kalk. EK-Zinsen = Zusatzkosten
    "K1-L2-016": ["A2-009"],                       # Anderskosten
    "K1-L2-017": ["A2-015"],                       # Teilkostenrechnung
    "K1-L2-018": ["A2-011"],                       # fixe Kosten
    "K1-L2-019": ["A2-012", "A2-013"],             # Gesamtkosten rechnen
    "K1-L2-020": ["A2-015"],                       # Normalkosten
    "K1-L2-021": ["A2-015"],                       # neuere Konzepte
    "K1-L2-022": ["A2-007"],                       # drei Kriterien
    "K1-L2-023": ["A2-009"],                       # Grund-/Anders-/Zusatzkosten
    "K1-L2-024": ["A2-003"],                       # vier Ebenen
    "K1-L2-025": ["A2-015"],                       # Systeme der KLR
    "K1-L2-026": ["A2-012", "A2-013", "A2-011"],   # Kostenfunktion rechnen
    "K1-L2-027": ["A2-003", "A2-005"],             # Geldvermögen + Vorfälle
    "K1-L2-028": ["A2-009", "A2-005"],             # Zuordnung Grund/Anders/Zusatz/neutral
    "K1-L2-029": ["A2-005", "A2-003"],             # Zuordnung Ein-/Auszahlung, Einnahme/Ausgabe
    # ---------------- Lektion 3 ----------------
    "K1-L3-001": ["A3-017"],                       # Fertigungslöhne Einzelkosten
    "K1-L3-002": ["A3-005"],                       # Gliederung nach Art der Erfassung
    "K1-L3-003": ["A3-013", "A3-014"],             # periodischer Durchschnitt
    "K1-L3-004": ["A3-021", "A3-022"],             # kalk. Abschreibung rechnen
    "K1-L3-005": ["A3-017"],                       # Fertigungslohn je Stück
    "K1-L3-006": ["A3-004"],                       # Prinzipien
    "K1-L3-007": ["A3-003"],                       # Aufgabe KoA-Rechnung
    "K1-L3-008": ["A3-004"],                       # Periodengerechtigkeit 1/12
    "K1-L3-009": ["A3-005"],                       # Kapitalkosten
    "K1-L3-010": ["A3-005"],                       # unechte Gemeinkosten
    "K1-L3-011": ["A3-008"],                       # erster Schritt Abgrenzungsrechnung
    "K1-L3-012": ["A3-009", "A3-008"],             # Betriebsergebnis rechnen
    "K1-L3-013": ["A3-012"],                       # Zugangsmethode
    "K1-L3-014": ["A3-012"],                       # Inventurverfahren rechnen
    "K1-L3-015": ["A3-012"],                       # Skontration
    "K1-L3-016": ["A3-012"],                       # retrograd
    "K1-L3-017": ["A3-013"],                       # Festpreisverfahren
    "K1-L3-018": ["A3-013"],                       # permanenter Durchschnitt
    "K1-L3-019": ["A3-015"],                       # Betriebsstoffe
    "K1-L3-020": ["A3-017"],                       # Sozialkosten
    "K1-L3-021": ["A3-017"],                       # Abgaben: Kfz-Steuer
    "K1-L3-022": ["A3-030"],                       # kalk. Unternehmerlohn
    "K1-L3-023": ["A3-023"],                       # fünf Schritte kalk. Zinsen
    "K1-L3-024": ["A3-012"],                       # vier Verbrauchsverfahren
    "K1-L3-025": ["A3-020", "A3-021", "A3-022"],   # AfA vs. kalk. Abschreibung
    "K1-L3-026": ["A3-031", "A3-027"],             # kalk. Miete, Wagnisse
    "K1-L3-027": ["A3-021", "A3-020", "A3-022"],   # AfA und kalk. Abschreibung rechnen
    "K1-L3-028": ["A3-023", "A3-025", "A3-026"],   # kalk. Zinsen rechnen
    "K1-L3-029": ["A3-012", "A3-014", "A3-013"],   # Inventur + Durchschnitt + Fifo/Lifo
    "K1-L3-030": ["A3-017"],                       # Fertigungslohn + Sozialkosten
    # ---------------- Lektion 4 ----------------
    "K1-L4-001": ["A4-003"],                       # Wo?
    "K1-L4-002": ["A4-014", "A4-017"],             # Rückleistung im Stufenleiterverfahren
    "K1-L4-003": ["A4-005"],                       # Vertrieb = Endkostenstelle
    "K1-L4-004": ["A4-022", "A4-024"],             # Herstellkosten vs. Herstellungskosten
    "K1-L4-005": ["A4-021", "A4-020"],             # MGK/MEK
    "K1-L4-006": ["A4-024", "A4-023"],             # HK Fertigung vs. Umsatz
    "K1-L4-007": ["A4-003", "A4-007"],             # Fokus Gemeinkosten
    "K1-L4-008": ["A4-004"],                       # Kriterien Kostenstellenbildung
    "K1-L4-009": ["A4-005"],                       # allgemeiner Bereich
    "K1-L4-010": ["A4-005"],                       # Nebenkostenstellen
    "K1-L4-011": ["A4-005"],                       # Vorkostenstellen
    "K1-L4-012": ["A4-006"],                       # zweiter Schritt
    "K1-L4-013": ["A4-007"],                       # BAB-Aufbau
    "K1-L4-014": ["A4-009"],                       # Kostenstelleneinzelkosten
    "K1-L4-015": ["A4-009"],                       # Mengenschlüssel
    "K1-L4-016": ["A4-010", "A4-011"],             # Heizkosten verteilen
    "K1-L4-017": ["A4-013"],                       # wann Vorkostenstellen
    "K1-L4-018": ["A4-014"],                       # Anbauverfahren
    "K1-L4-019": ["A4-014"],                       # Gleichungsverfahren
    "K1-L4-020": ["A4-025"],                       # Verrechnungssatz €/h
    "K1-L4-021": ["A4-024", "A4-022"],             # HK des Umsatzes als Bezugsgröße
    "K1-L4-022": ["A4-030", "A4-031"],             # Unterdeckung Material
    "K1-L4-023": ["A4-006"],                       # drei Schritte + Zusatz
    "K1-L4-024": ["A4-004"],                       # vier Kriterien
    "K1-L4-025": ["A4-014", "A4-015"],             # Stufenleiter vs. Gleichungsverfahren
    "K1-L4-026": ["A4-005"],                       # Gliederungsmöglichkeiten
    "K1-L4-027": ["A4-021", "A4-020", "A4-023"],   # Zuschlagssätze rechnen
    "K1-L4-028": ["A4-015", "A4-017", "A4-014"],   # Stufenleiter rechnen
    "K1-L4-029": ["A4-014"],                       # Gleichungsverfahren rechnen
    "K1-L4-030": ["A4-031", "A4-028", "A4-030"],   # Normal-GK, Über-/Unterdeckung
    # ---------------- Lektion 5 ----------------
    "K1-L5-001": ["A5-004"],                       # Divisionskalkulation
    "K1-L5-002": ["A5-024", "A5-025"],             # UKV rechnen
    "K1-L5-003": ["A5-015", "A5-016", "A5-018"],   # Vorwärtskalkulation
    "K1-L5-004": ["A5-024", "A5-025", "A5-021"],   # UKV rechnen + Voraussetzungen
    "K1-L5-005": ["A5-004"],                       # Äquivalenzziffern
    "K1-L5-006": ["A5-003"],                       # Kostenträgerbegriff
    "K1-L5-007": ["A5-003"],                       # Aufgabe Stückrechnung
    "K1-L5-008": ["A5-019", "A5-003"],             # langfristige Preisuntergrenze
    "K1-L5-009": ["A5-004"],                       # Schiffbau
    "K1-L5-010": ["A5-004"],                       # Kuppelproduktion
    "K1-L5-011": ["A5-012"],                       # summarisch
    "K1-L5-012": ["A5-012", "A5-005"],             # differenziert: KoSt-Rechnung nötig
    "K1-L5-013": ["A5-012"],                       # Verrechnungssatzkalkulation
    "K1-L5-014": ["A5-012", "A5-013"],             # Sondereinzelkosten Vertrieb
    "K1-L5-015": ["A5-012", "A5-013"],             # MGK je LE
    "K1-L5-016": ["A5-014"],                       # Skonto vs. Rabatt
    "K1-L5-017": ["A5-016"],                       # ZVP = BVP / (1 - s)
    "K1-L5-018": ["A5-017"],                       # Rückwärtskalkulation
    "K1-L5-019": ["A5-021", "A5-022"],             # GKV
    "K1-L5-020": ["A5-021"],                       # UKV falsche Aussage
    "K1-L5-021": ["A5-015"],                       # Gewinnaufschlag-Basis
    "K1-L5-022": ["A5-003"],                       # Stück- vs. Zeitrechnung
    "K1-L5-023": ["A5-004"],                       # Fertigungsverfahren -> Kalkulation
    "K1-L5-024": ["A5-021"],                       # GKV vs. UKV
    "K1-L5-025": ["A5-013", "A5-014", "A5-015"],   # Schema + Absatzkalkulation
    "K1-L5-026": ["A5-009", "A5-010"],             # Äquivalenzziffern rechnen
    "K1-L5-027": ["A5-008"],                       # zweistufige Division
    "K1-L5-028": ["A5-013", "A5-012"],             # differenzierte Zuschlagskalk. rechnen
    "K1-L5-029": ["A5-017", "A5-015"],             # Rückwärtskalkulation rechnen
    "K1-L5-030": ["A5-022", "A5-024", "A5-021"],   # GKV und UKV rechnen
}

# Fragen, deren Stoff die Lernfassung nicht (vollständig) abdeckt
NOTES = {
    "K1-L1-005": "Teil 2 (grundsätzliche Fragestellungen von Managemententscheidungen: Märkte, Strategien, Produkte, Sortiment, Wertschöpfungskette/-tiefe, Standort, Rechtsform, Organisation) fehlt; A1-003 nennt nur die Leitfragen strategisch/operativ.",
    "K1-L2-005": "Die Lernfassung hat Abgrenzungsbeispiele nur für die Auszahlungs-/Ausgaben-/Aufwandsseite (A2-005); Beispiele für Einzahlung/Einnahme/Ertrag/Leistung (Bareinlage, Zielverkauf, erhaltene Anzahlung, Bestandserhöhung, Finanzerträge) fehlen.",
    "K1-L2-026": "Grenzkosten (= kv bei linearem Verlauf) und die Fixkostendegression (sinkende Stückkosten) werden in der Lernfassung nicht erklärt; nur Kostenfunktion und ein Stückkostenbeispiel.",
    "K1-L2-029": "Fälle der Einzahlungs-/Einnahmeseite (Forderungseingang und Darlehensaufnahme = Einzahlung ohne Einnahme, Zielverkauf = Einnahme ohne Einzahlung) sind in A2-005 nicht als Beispiele enthalten.",
    "K1-L3-009": "A3-005 nennt Kapitalkosten nur als Kategorie; welche Positionen dazugehören (Zinsen, kalk. Zinsen, kalk. Abschreibungen) und die Abgrenzung zu Frachten/Kammerbeiträgen/Werkzeug fehlen.",
    "K1-L3-029": "Fifo/Lifo werden in A3-013 nur als Verbrauchsfolgeverfahren genannt; der Rechenweg (Teil c) fehlt.",
    "K1-L4-029": "Das Gleichungsverfahren ist in A4-014 nur qualitativ beschrieben; Aufstellen und Lösen des Gleichungssystems (abgegebene Menge · Preis = primäre GK + empfangene Menge · Preis) fehlt.",
}


def main():
    lf = json.load(open(os.path.join(HERE, "lernfassung.json"), encoding="utf-8"))["BKLR01"]
    qs = json.load(open(os.path.join(HERE, "questions_BKLR01.json"), encoding="utf-8"))

    blocks = {}
    for les, data in lf.items():
        for b in data["blocks"]:
            blocks[b["id"]] = dict(b, lesson=int(les))

    errors = []
    qids = [q["id"] for q in qs]
    qles = {q["id"]: q["lesson"] for q in qs}
    if set(qids) != set(ANCHOR):
        errors.append("ID-Menge weicht ab: fehlend %s, zuviel %s" % (
            sorted(set(qids) - set(ANCHOR)), sorted(set(ANCHOR) - set(qids))))
    cross = []
    for qid, ids in ANCHOR.items():
        if not 1 <= len(ids) <= 3:
            errors.append("%s: %d IDs" % (qid, len(ids)))
        if len(set(ids)) != len(ids):
            errors.append("%s: doppelte ID" % qid)
        for bid in ids:
            if bid not in blocks:
                errors.append("%s: Block %s existiert nicht" % (qid, bid))
                continue
            b = blocks[bid]
            if b["kind"] == "h3" or b.get("tp"):
                errors.append("%s: Block %s ist h3/tp" % (qid, bid))
            if b["lesson"] != qles.get(qid):
                cross.append((qid, bid))
        main_b = blocks.get(ids[0])
        if main_b and main_b["text"].startswith("Kernaussage"):
            errors.append("%s: Hauptstelle ist Kernaussage" % qid)
    for qid in NOTES:
        if qid not in ANCHOR:
            errors.append("Notiz für unbekannte Frage %s" % qid)
    if cross:
        errors.append("lektionsfremde Blöcke ohne Notiz: %s" % cross)

    print("Fragen:", len(qids), "| zugeordnet:", len(ANCHOR))
    print("Fehler:", errors if errors else "keine")
    if errors:
        raise SystemExit(1)

    out = {q: ANCHOR[q] for q in qids}  # Reihenfolge wie Fragendatei
    with open(os.path.join(HERE, "patch_anchor_BKLR01.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")

    lines = [
        "# Anker-Notizen BKLR01",
        "",
        "Fragen, deren Stoff die Lernfassung nicht oder nur teilweise abdeckt. "
        "Zugeordnet ist jeweils der nächstverwandte Block.",
        "",
        "Lektionsfremde Anker: keine (alle Anker liegen in der Lektion der Frage).",
        "",
    ]
    for qid in qids:
        if qid in NOTES:
            lines.append("- **%s** → %s: %s" % (qid, ", ".join(ANCHOR[qid]), NOTES[qid]))
    with open(os.path.join(HERE, "anchor_notes_BKLR01.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    # Statistik
    cnt_all = Counter(b for ids in ANCHOR.values() for b in ids)
    cnt_main = Counter(ids[0] for ids in ANCHOR.values())
    print("IDs je Frage:", dict(sorted(Counter(len(v) for v in ANCHOR.values()).items())))
    print("\nVerteilung (Block: gesamt / davon Hauptstelle):")
    for les, data in lf.items():
        row = []
        for b in data["blocks"]:
            if b["kind"] == "h3" or b.get("tp"):
                continue
            row.append("%s:%d/%d" % (b["id"], cnt_all[b["id"]], cnt_main[b["id"]]))
        print("  L%s  %s" % (les, "  ".join(row)))
    print("\nInhaltliche Blöcke ohne Frage:")
    for les, data in lf.items():
        for b in data["blocks"]:
            if b["kind"] == "h3" or b.get("tp") or cnt_all[b["id"]]:
                continue
            print("  %s [%s %s] %s" % (b["id"], b["sec"] or "-", b["kind"], b["text"][:90]))
    print("\nEinträge in anchor_notes:", len(NOTES))


if __name__ == "__main__":
    main()
