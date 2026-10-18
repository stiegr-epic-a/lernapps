"""Lektion 2: Kostenfunktion, Geldvermoegen."""
from film_common import F, T, anteil, summe, differenz, teilen, vergleich, save

D = {}

# ---------------------------------------------------------------- K1-L2-026
Kf, kv, m1, m2 = 36000, 12.5, 4000, 6000
D["K1-L2-026"] = [
    F("Stell dir die Gesamtkosten wie einen Handyvertrag vor: eine feste Grundgebühr plus ein Betrag für jede Einheit. Genau das schreibst du jetzt als Kostenfunktion auf.",
      "Gesamtkosten gleich Fixkosten plus variable Stückkosten mal Menge.",
      "",
      "Eingesetzt heißt das: Gesamtkosten gleich 36.000 Euro plus 12,50 Euro mal Anzahl der Kisten. Die 36.000 Euro fallen immer an, jede Kiste legt 12,50 Euro drauf."),
    F("Zuerst rechnest du aus, was alle 4.000 Kisten zusammen an variablen Kosten verursachen. Jede Kiste braucht Rohstoffe und Arbeit, also wächst dieser Teil mit der Menge.",
      "Variable Kosten gleich variable Stückkosten mal Menge.",
      "Also 12,50 Euro mal 4.000 Kisten.",
      "Das ergibt 50.000,00 Euro. So viel kosten Rohstoffe und Fertigungslöhne für alle 4.000 Kisten zusammen."),
    F("Jetzt legst du die Fixkosten obendrauf. Miete und Gehälter fallen in jedem Fall an, egal wie viele Kisten du abfüllst.",
      "Gesamtkosten gleich Fixkosten plus variable Kosten.",
      "Also 36.000 Euro plus 50.000,00 Euro.",
      "Das ergibt 86.000,00 Euro. Das sind die gesamten Monatskosten bei 4.000 Kisten.",
      summe([("Fixkosten", Kf), ("Variable Kosten", kv * m1)], "Gesamtkosten 4.000 Kisten", Kf + kv * m1)),
    F("Jetzt verteilst du die Gesamtkosten gleichmäßig auf alle Kisten, wie eine Restaurantrechnung, die du durch alle Gäste teilst. So siehst du, was eine Kiste im Schnitt kostet.",
      "Stückkosten gleich Gesamtkosten geteilt durch Menge.",
      "Also 86.000,00 Euro geteilt durch 4.000 Kisten.",
      "Das ergibt 21,50 Euro pro Kiste. Im Durchschnitt kostet dich jede Kiste also 21,50 Euro.",
      teilen("Gesamtkosten", Kf + kv * m1, "€", "Kisten", m1, "Kisten", "Stückkosten", (Kf + kv * m1) / m1, "€/Kiste")),
    F("Für die zweite Menge rechnest du die Gesamtkosten genauso aus, nur mit 6.000 statt 4.000 Kisten. Die Fixkosten bleiben dabei gleich.",
      "Gesamtkosten gleich Fixkosten plus variable Stückkosten mal Menge.",
      "Also 36.000 Euro plus 12,50 Euro mal 6.000 Kisten. Das sind 36.000 Euro plus 75.000,00 Euro.",
      "Das ergibt 111.000,00 Euro. Die Kosten steigen nur um den variablen Teil, die Fixkosten bleiben bei 36.000 Euro.",
      summe([("Fixkosten", Kf), ("Variable Kosten", kv * m2)], "Gesamtkosten 6.000 Kisten", Kf + kv * m2)),
    F("Wieder verteilst du die Gesamtkosten auf alle Kisten. Spannend ist der Vergleich mit vorhin: Wird eine Kiste bei mehr Menge billiger?",
      "Stückkosten gleich Gesamtkosten geteilt durch Menge.",
      "Also 111.000,00 Euro geteilt durch 6.000 Kisten.",
      "Das ergibt 18,50 Euro pro Kiste. Das sind 3 Euro weniger als bei 4.000 Kisten.",
      teilen("Gesamtkosten", Kf + kv * m2, "€", "Kisten", m2, "Kisten", "Stückkosten", (Kf + kv * m2) / m2, "€/Kiste")),
    F("Grenzkosten sind die Kosten einer einzigen zusätzlichen Kiste. Bei einer geraden Kostenlinie kommt für jede weitere Kiste immer derselbe Betrag dazu.",
      "Grenzkosten gleich Kosten bei einer Kiste mehr minus bisherige Kosten. Das sind genau die variablen Stückkosten.",
      "Also Grenzkosten gleich variable Stückkosten, das sind 12,50 Euro.",
      "Die Grenzkosten betragen 12,50 Euro pro Kiste. Die Fixkosten ändern sich durch eine Kiste mehr nicht, nur die variablen Kosten kommen dazu.",
      differenz("Kosten bei 4.001 Kisten", Kf + kv * (m1 + 1), "Kosten bei 4.000 Kisten", Kf + kv * m1, "Grenzkosten", kv)),
    T("Zum Schluss erklärst du, warum eine Kiste bei mehr Menge im Schnitt billiger wird. Der Trick steckt in den Fixkosten.",
      "Die 36.000 Euro Fixkosten verteilen sich auf mehr Kisten: 9,00 Euro je Kiste bei 4.000, nur 6,00 Euro bei 6.000. Das heißt Fixkostendegression.",
      vergleich("Fixkosten je Kiste bei 4.000", Kf / m1, "Fixkosten je Kiste bei 6.000", Kf / m2, "Ersparnis je Kiste", Kf / m1 - Kf / m2, "€/Kiste")),
]

# ---------------------------------------------------------------- K1-L2-027
GV_FORMEL = "Geldvermögen gleich Zahlungsmittel plus kurzfristige Forderungen minus kurzfristige Verbindlichkeiten."
D["K1-L2-027"] = [
    F("Das Geldvermögen zeigt, wie viel Geld dir unterm Strich gehört. Stell dir vor: Bargeld in der Tasche, plus was Freunde dir schulden, minus was du anderen schuldest.",
      GV_FORMEL,
      "Also 25.000 Euro plus 8.000 Euro minus 12.000 Euro.",
      "Das ergibt 21.000,00 Euro. So viel Geldvermögen hat das Unternehmen zu Monatsbeginn.",
      differenz("Kasse plus Forderungen", 25000 + 8000, "Verbindlichkeiten", 12000, "Geldvermögen", 21000)),
    T("Jetzt ordnest du die vier Vorfälle ein. Prüfe dafür zwei Fragen: Ändert sich der Kassen- und Bankbestand? Und ändert sich das Geldvermögen?",
      "Vorfall 1 ist nur eine Auszahlung, Vorfall 2 nur eine Einnahme. Vorfall 3 ist Einzahlung und Einnahme zugleich, Vorfall 4 ist nur eine Ausgabe."),
    F("Jetzt schreibst du den Kassen- und Bankbestand fort. Nur Vorfälle, bei denen wirklich Geld fließt, verändern ihn. Zielgeschäfte zählen hier nicht.",
      "Zahlungsmittel am Ende gleich Anfangsbestand plus Einzahlungen minus Auszahlungen.",
      "Also 25.000 Euro minus 5.000 Euro Überweisung plus 3.000 Euro Barverkauf.",
      "Das ergibt 23.000,00 Euro. So viel Geld liegt am Monatsende tatsächlich in der Kasse und auf der Bank.",
      differenz("Anfang plus Barverkauf", 25000 + 3000, "Überweisung", 5000, "Zahlungsmittel Ende", 23000)),
    F("Beim Verkauf auf Ziel zahlt der Kunde später, wie beim Anschreiben im Laden. Deine Forderungen steigen also.",
      "Forderungen am Ende gleich Anfangsbestand plus neue Forderungen.",
      "Also 8.000 Euro plus 9.000 Euro.",
      "Das ergibt 17.000,00 Euro. So viel schulden dir die Kunden am Monatsende.",
      summe([("Forderungen Anfang", 8000), ("Verkauf auf Ziel", 9000)], "Forderungen Ende", 17000)),
    F("Jetzt schaust du auf deine Schulden. Die bezahlte Lieferantenrechnung senkt sie, der Rohstoffkauf auf Ziel erhöht sie wieder.",
      "Verbindlichkeiten am Ende gleich Anfangsbestand minus Tilgung plus neue Verbindlichkeiten.",
      "Also 12.000 Euro minus 5.000 Euro plus 4.000 Euro.",
      "Das ergibt 11.000,00 Euro. So viel muss das Unternehmen am Monatsende noch an Lieferanten zahlen.",
      differenz("Anfang plus Rohstoffkauf", 12000 + 4000, "Tilgung", 5000, "Verbindlichkeiten Ende", 11000)),
    F("Zum Schluss setzt du die neuen Bestände in dieselbe Formel wie am Monatsanfang ein. So siehst du, wie sich dein Geldvermögen verändert hat.",
      GV_FORMEL,
      "Also 23.000,00 Euro plus 17.000,00 Euro minus 11.000,00 Euro.",
      "Das ergibt 29.000,00 Euro. Das Geldvermögen ist um 8.000 Euro gestiegen, weil du Waren für 12.000 Euro verkauft und Rohstoffe für 4.000 Euro gekauft hast.",
      differenz("Kasse plus Forderungen", 23000 + 17000, "Verbindlichkeiten", 11000, "Geldvermögen", 29000)),
]

# ---------------------------------------------------------------- K1-L2-019
D["K1-L2-019"] = [
    F("Die variablen Kosten wachsen mit jedem Stück, wie die Spritkosten mit jedem gefahrenen Kilometer. Du multiplizierst also die variablen Stückkosten mit der Menge.",
      "Variable Kosten gleich variable Stückkosten mal Menge.",
      "Also 5,00 Euro mal 4.000 Stück.",
      "Das ergibt 20.000,00 Euro. So viel kosten alle 4.000 Stück zusammen an variablen Kosten."),
    F("Die Fixkosten fallen immer an, egal wie viel du produzierst. Du addierst sie zu den variablen Kosten.",
      "Gesamtkosten gleich Fixkosten plus variable Stückkosten mal Menge.",
      "Also 20.000 Euro plus 20.000,00 Euro.",
      "Das ergibt 40.000,00 Euro. Das sind die Gesamtkosten im Monat bei 4.000 Stück.",
      summe([("Fixkosten", 20000), ("Variable Kosten", 20000)], "Gesamtkosten", 40000)),
]

if __name__ == "__main__":
    save("L2", D)
