# Manuelle Zuordnung Prüfungsfrage -> Lernfassungs-Blöcke (BKLR02), erste ID = Hauptstelle
import json, os, sys
from collections import Counter
os.chdir(sys.argv[1])
A = {
# ---- Lektion 1 Teilkostenrechnung
"K2-L1-001": ["B1-001"],                    # Voll vs. Teil nach Umfang: nur in Kernaussage ausdrücklich
"K2-L1-002": ["B1-003"],
"K2-L1-003": ["B1-016"],
"K2-L1-004": ["B1-004", "B1-009"],
"K2-L1-005": ["B1-012", "B1-011", "B1-013"],
"K2-L1-006": ["B1-005"],
"K2-L1-007": ["B1-003"],
"K2-L1-008": ["B1-003"],
"K2-L1-009": ["B1-006"],
"K2-L1-010": ["B1-005"],
"K2-L1-011": ["B1-005"],
"K2-L1-012": ["B1-008"],
"K2-L1-013": ["B1-010"],
"K2-L1-014": ["B1-011"],
"K2-L1-015": ["B1-011"],
"K2-L1-016": ["B1-009"],
"K2-L1-017": ["B1-015", "B1-014"],
"K2-L1-018": ["B1-014"],
"K2-L1-019": ["B1-016"],
"K2-L1-020": ["B1-018"],
"K2-L1-021": ["B1-005"],
"K2-L1-022": ["B1-004", "B1-003", "B1-009"],
"K2-L1-023": ["B1-011", "B1-012"],
"K2-L1-024": ["B1-010", "B1-016", "B1-018"],
"K2-L1-025": ["B1-012", "B1-013"],
"K2-L1-026": ["B1-004", "B1-005", "B1-018"],
"K2-L1-027": ["B1-015", "B1-014", "B1-016"],
# ---- Lektion 2 Deckungsbeitragsrechnung
"K2-L2-001": ["B2-016"],
"K2-L2-002": ["B2-027", "B2-006"],
"K2-L2-003": ["B2-024"],
"K2-L2-004": ["B2-016"],
"K2-L2-005": ["B2-009", "B2-008"],
"K2-L2-006": ["B2-016"],
"K2-L2-007": ["B2-004", "B2-005"],
"K2-L2-008": ["B2-009", "B2-010", "B2-008"],
"K2-L2-009": ["B2-026"],
"K2-L2-010": ["B2-003"],
"K2-L2-011": ["B2-004", "B2-005"],
"K2-L2-012": ["B2-006"],
"K2-L2-013": ["B2-006"],
"K2-L2-014": ["B2-006"],
"K2-L2-015": ["B2-006"],
"K2-L2-016": ["B2-009"],
"K2-L2-017": ["B2-009", "B2-010"],
"K2-L2-018": ["B2-009", "B2-010"],
"K2-L2-019": ["B2-011"],
"K2-L2-020": ["B2-013"],
"K2-L2-021": ["B2-015"],
"K2-L2-022": ["B2-015"],
"K2-L2-023": ["B2-017", "B2-021"],
"K2-L2-024": ["B2-021", "B2-016"],
"K2-L2-025": ["B2-016", "B2-019", "B2-020"],
"K2-L2-026": ["B2-024"],
"K2-L2-027": ["B2-026"],
"K2-L2-028": ["B2-017"],
"K2-L2-029": ["B2-004"],
"K2-L2-030": ["B2-006"],
"K2-L2-031": ["B2-015", "B2-016"],
"K2-L2-032": ["B2-024"],
"K2-L2-033": ["B2-016", "B2-017", "B2-021"],
"K2-L2-034": ["B2-009", "B2-011", "B2-010"],
"K2-L2-035": ["B2-009", "B2-012", "B2-010"],
"K2-L2-036": ["B2-016", "B2-017", "B2-021"],
"K2-L2-037": ["B2-004", "B2-017", "B2-005"],
"K2-L2-038": ["B2-027", "B2-026"],
"K2-L2-039": ["B2-024"],
# ---- Lektion 3 Prozesskostenrechnung
"K2-L3-001": ["B3-013"],
"K2-L3-002": ["B3-029", "B3-028"],
"K2-L3-003": ["B3-014", "B3-013"],
"K2-L3-004": ["B3-003"],
"K2-L3-005": ["B3-004"],
"K2-L3-006": ["B3-003"],
"K2-L3-007": ["B3-005", "B3-013"],
"K2-L3-008": ["B3-005"],
"K2-L3-009": ["B3-006"],
"K2-L3-010": ["B3-010"],
"K2-L3-011": ["B3-012"],
"K2-L3-012": ["B3-009"],
"K2-L3-013": ["B3-019", "B3-020"],
"K2-L3-014": ["B3-022", "B3-023"],
"K2-L3-015": ["B3-019", "B3-020"],
"K2-L3-016": ["B3-021"],
"K2-L3-017": ["B3-031"],
"K2-L3-018": ["B3-004"],
"K2-L3-019": ["B3-006"],
"K2-L3-020": ["B3-009", "B3-012", "B3-014"],
"K2-L3-021": ["B3-031", "B3-032"],
"K2-L3-022": ["B3-019", "B3-022", "B3-026"],
"K2-L3-023": ["B3-028", "B3-026", "B3-027"],
"K2-L3-024": ["B3-026", "B3-031", "B3-025"],
# ---- Lektion 4 Plankostenrechnung
"K2-L4-001": ["B4-020", "B4-019"],
"K2-L4-002": ["B4-019", "B4-018"],
"K2-L4-003": ["B4-004", "B4-005"],
"K2-L4-004": ["B4-009", "B4-007", "B4-010"],
"K2-L4-005": ["B4-018", "B4-019", "B4-020"],
"K2-L4-006": ["B4-005"],
"K2-L4-007": ["B4-003"],
"K2-L4-008": ["B4-005"],
"K2-L4-009": ["B4-007"],
"K2-L4-010": ["B4-006"],
"K2-L4-011": ["B4-007"],
"K2-L4-012": ["B4-015"],
"K2-L4-013": ["B4-009", "B4-010"],
"K2-L4-014": ["B4-010", "B4-009"],
"K2-L4-015": ["B4-010", "B4-012"],
"K2-L4-016": ["B4-010", "B4-012"],
"K2-L4-017": ["B4-012", "B4-010"],
"K2-L4-018": ["B4-010"],
"K2-L4-019": ["B4-012", "B4-013"],
"K2-L4-020": ["B4-016", "B4-015"],
"K2-L4-021": ["B4-007"],
"K2-L4-022": ["B4-019", "B4-020"],
"K2-L4-023": ["B4-005", "B4-004"],
"K2-L4-024": ["B4-007", "B4-006"],
"K2-L4-025": ["B4-010", "B4-012", "B4-013"],
"K2-L4-026": ["B4-015", "B4-016", "B4-007"],
"K2-L4-027": ["B4-010", "B4-012"],
"K2-L4-028": ["B4-010", "B4-013", "B4-020"],
"K2-L4-029": ["B4-010", "B4-012"],
"K2-L4-030": ["B4-019", "B4-020"],
"K2-L4-031": ["B4-016", "B4-017", "B4-010"],
# ---- Lektion 5 Target Costing / Life Cycle Costing
"K2-L5-001": ["B5-006"],
"K2-L5-002": ["B5-013"],
"K2-L5-003": ["B5-009"],
"K2-L5-004": ["B5-007", "B5-009"],
"K2-L5-005": ["B5-007", "B5-009"],
"K2-L5-006": ["B5-006"],
"K2-L5-007": ["B5-003"],
"K2-L5-008": ["B5-003"],
"K2-L5-009": ["B5-004"],
"K2-L5-010": ["B5-005"],
"K2-L5-011": ["B5-006"],
"K2-L5-012": ["B5-010"],
"K2-L5-013": ["B5-007", "B5-008"],
"K2-L5-014": ["B5-007", "B5-008"],
"K2-L5-015": ["B5-008", "B5-009"],
"K2-L5-016": ["B5-010", "B5-009"],
"K2-L5-017": ["B5-011"],
"K2-L5-018": ["B5-015"],
"K2-L5-019": ["B5-016"],
"K2-L5-020": ["B5-016", "B5-015"],
"K2-L5-021": ["B5-003"],
"K2-L5-022": ["B5-004"],
"K2-L5-023": ["B5-009", "B5-007", "B5-004"],
"K2-L5-024": ["B5-016", "B5-015", "B5-017"],
"K2-L5-025": ["B5-005", "B5-006"],
"K2-L5-026": ["B5-007", "B5-009", "B5-008"],
"K2-L5-027": ["B5-006", "B5-007", "B5-008"],
"K2-L5-028": ["B5-015", "B5-013"],
}

LF = json.load(open("lernfassung.json"))["BKLR02"]
Q = json.load(open("questions_BKLR02.json"))
blocks = {b["id"]: (les, b) for les in LF for b in LF[les]["blocks"]}
err = []
qids = [q["id"] for q in Q]
if set(qids) != set(A): err.append(f"ID-Mismatch: fehlend {set(qids)-set(A)}, extra {set(A)-set(qids)}")
for q in Q:
    ids = A.get(q["id"], [])
    if not 1 <= len(ids) <= 3: err.append(f"{q['id']}: {len(ids)} IDs")
    if len(set(ids)) != len(ids): err.append(f"{q['id']}: doppelte IDs")
    for i, bid in enumerate(ids):
        if bid not in blocks: err.append(f"{q['id']}: {bid} existiert nicht"); continue
        les, b = blocks[bid]
        if les != str(q["lesson"]): err.append(f"{q['id']}: {bid} aus Lektion {les}")
        if b["kind"] == "h3" or b.get("tp"): err.append(f"{q['id']}: {bid} ist h3/tp")
print("Fragen:", len(Q), "Einträge:", len(A), "Fehler:", len(err))
for e in err: print("  ", e)
if err: sys.exit(1)
json.dump({q["id"]: A[q["id"]] for q in Q}, open("patch_anchor_BKLR02.json", "w"), ensure_ascii=False, indent=1)

allc = Counter(b for v in A.values() for b in v)
mainc = Counter(v[0] for v in A.values())
print("\nVerteilung (Block: gesamt / davon Hauptstelle):")
for les in LF:
    print(f" Lektion {les}:", ", ".join(f"{b['id']}={allc[b['id']]}/{mainc[b['id']]}" for b in LF[les]["blocks"] if allc[b['id']]))
print("\nInhaltliche Blöcke ohne Frage:")
for les in LF:
    for b in LF[les]["blocks"]:
        if b["kind"] != "h3" and not b.get("tp") and not allc[b["id"]]:
            print(f"  {b['id']} ({b['sec'] or 'Kernaussage'}, {b['kind']}): {b['text'][:90]}")
print("\nKernaussage als Hauptstelle:", [q for q, v in A.items() if blocks[v[0]][1]["text"].startswith("Kernaussage")])
print("Größte Hauptstellen-Häufung:", mainc.most_common(5))
