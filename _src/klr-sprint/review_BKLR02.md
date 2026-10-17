# Review BKLR02: Funde beim Nachrechnen

Alle 48 Fragen mit Rechenanteil (23 calc, 25 MC) wurden mit Python nachgerechnet (2 Nachkommastellen, kaufmännisch gerundet). `questions_BKLR02.json` wurde nicht verändert.

## Rechen- bzw. Lösungsfehler

### K2-L5-027 (calc, 5.1 Target Costing)
- **Problem:** In `steps[5]` und in `result` steht beim Zielkostenindex K1 der Wert **0,92**. Das subResult „Zielkostenindex K1“ hat dagegen den Wert **0.93**. Rechenweg/Ergebnistext und subResult widersprechen sich.
- **Rechnung:** Kostenanteil K1 = 96 / 296 · 100 = 32,43 %. Zielkostenindex = 30 / 32,43 = 0,9251, gerundet **0,93**. Ohne Rundung des Zwischenwerts kommt genau 0,925 heraus, kaufmännisch gerundet ebenfalls 0,93.
- **Korrekter Wert:** 0,93. Das subResult (0.93) ist richtig. Zu korrigieren sind:
  - `steps[5]`: „… Zielkostenindex K1 = 30 % / 32,43 % = 0,93 < 1 → zu aufwendig“
  - `result`: „… K1: Allowable Costs 81,60 €, Lücke 14,40 €, Zielkostenindex 0,93“
- Der Guide verwendet 0,93, passend zum subResult.

## Hinweise (keine Rechenfehler)

### K2-L1-009 (mc): Angabe zu den Fixkosten mehrdeutig
- Gegeben sind 50.000 € fixe Kosten pro Periode bei 1.000 Stück. Würde man diese vollständig auf V verteilen, ergäbe die Vollkostenrechnung 55,50 €/Stück und damit einen Verlust von 45,50 €/Stück, nicht 0,50 €/Stück. Der angegebene Verlust von 0,50 €/Stück setzt voraus, dass V nur 5,00 €/Stück (5.000 €) Fixkosten zugerechnet bekommt. Die 50.000 € sind also offenbar die Fixkosten des ganzen Unternehmens.
- Die Lösung (Deckungsbeitrag 4.500 €) stimmt. Vorschlag zur Klarstellung: „fixe Kosten des Unternehmens 50.000 € pro Periode“.

### `numeric` ist nicht immer der letzte Wert im Rechenweg
- Bei K2-L1-027, K2-L2-035, K2-L2-039, K2-L3-022, K2-L4-029, K2-L4-031 und K2-L5-027 bezeichnet `numeric` ein Zwischenergebnis, nicht den letzten Wert des Rechenwegs. Die Guides folgen der Reihenfolge der Teilaufgaben. Ihr letzter rechnender Schritt liefert deshalb das letzte subResult, und der `numeric`-Wert kommt weiter vorne als `wert` vor.
- Das ist kein Fehler, sollte aber bekannt sein, falls die App „Endwert = numeric“ erwartet.
