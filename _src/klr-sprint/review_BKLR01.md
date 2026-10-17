# Review BKLR01 – Prüfung der Rechenfragen

Geprüft: alle 17 calc-Fragen und 13 MC-Fragen mit Rechenanteil (K1-L2-019, K1-L3-004, K1-L3-005, K1-L3-008, K1-L3-012, K1-L3-014, K1-L4-016, K1-L4-020, K1-L4-022, K1-L5-002, K1-L5-015, K1-L5-017, K1-L5-018). Jede Zahl wurde mit Python nachgerechnet (kaufmännisch gerundet, 2 Nachkommastellen).

## Rechen- oder Lösungsfehler

Keine. Alle `steps`, `result`, `numeric` und `subResults` der calc-Fragen sowie `options[answer]` und `explanation` der MC-Fragen stimmen.

## Hinweise (keine Fehler, Frage unverändert)

| ID | Problem | Empfehlung / korrekter Wert |
|---|---|---|
| K1-L4-030 | Die Aufgabe sagt „Material 15 %, Fertigung 125 %, Verwaltung 10 % und Vertrieb 5 % (jeweils der Normal-Herstellkosten)“. Das liest sich so, als bezögen sich alle vier Sätze auf die Normal-Herstellkosten. Die Musterlösung bezieht Material und Fertigung richtigerweise auf MEK bzw. FEK. | Klarer formulieren: „Material 15 % (auf MEK), Fertigung 125 % (auf FEK), Verwaltung 10 % und Vertrieb 5 % (jeweils auf die Normal-Herstellkosten)“. Die Werte bleiben gleich (Gesamt-Überdeckung 5.000 €). |
| K1-L5-028 | Ähnlich: „Material 10 %, Fertigung 150 %, Verwaltung 12 % und Vertrieb 5 % (jeweils auf Herstellkosten)“ kann man auch auf Material und Fertigung beziehen. | Besser: „Verwaltung 12 % und Vertrieb 5 % (jeweils auf die Herstellkosten)“. Die Werte bleiben gleich (401,80 €). |
| K1-L4-028 | Das subResult „Verrechnungspreis Reparatur“ ist auf 42,67 €/h gerundet, die Musterlösung rechnet aber mit 42,6667 €/h weiter. Wer mit 42,67 weiterrechnet, kommt auf Material 3.933,50 €, Fertigung 20.001,00 €, Verwaltung 3.760,20 € und Vertrieb 2.306,80 € statt 3.933,33 / 20.000,00 / 3.760,00 / 2.306,67 €. | Im Aufgabentext ergänzen „mit dem ungerundeten Verrechnungspreis weiterrechnen“ oder bei der Eingabeprüfung eine Toleranz von etwa ±1,50 € zulassen. Im Guide steht dazu ein Tipp und eine Falle. |
| K1-L3-012 | In der explanation steht „Bilanzgewinn 30.000 €“. Gemeint ist das GuV-Ergebnis (Erträge − Aufwendungen = 30.000 €). Der Bilanzgewinn ist im HGB ein anderer Begriff. | „Bilanzgewinn“ durch „Gesamtergebnis laut GuV“ ersetzen. Die Rechnung (5.000 €) stimmt. |
| K1-L3-029 | Für Lifo sind keine Entnahmezeitpunkte angegeben. Die Musterlösung nimmt deshalb stillschweigend periodisches Lifo an (3.250,00 €). | Optional „(periodisches Lifo)“ ergänzen. |

## Hinweis zum Datenmodell (für die App-Logik)

Bei vier calc-Fragen ist `numeric` nicht der letzte Wert im Rechenweg, weil die Musterlösung mit einer weiteren Teilaufgabe endet. Die Guides halten die Reihenfolge der subResults ein. Der letzte `wert` ist dort also nicht gleich `numeric`; `numeric` kommt aber als `wert` vor:

- K1-L3-027: numeric 18.750 (kalkulatorische Abschreibung, Schritt 2), Rechenweg endet mit dem Unterschiedsbetrag 6.750 €
- K1-L3-029: numeric 3.210 (Durchschnittspreis, Schritt 5), Rechenweg endet mit Lifo 3.250 €
- K1-L4-028: numeric 20.000 (Fertigung, Schritt 7), Rechenweg endet mit Vertrieb 2.306,67 €
- K1-L5-029: numeric 82 (Gewinn in €, Schritt 4), Rechenweg endet mit 10,25 %
