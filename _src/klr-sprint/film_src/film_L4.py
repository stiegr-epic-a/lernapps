"""Lektion 4: Kostenstellenrechnung (Zuschlagssaetze, IBL, Normalkosten, Schluessel)."""
from film_common import F, T, anteil, summe, differenz, teilen, vergleich, save

D = {}

# ---------------------------------------------------------------- K1-L4-027
MEK, MGK, FEK, FGK, VwGK, VtGK = 80000, 12000, 100000, 150000, 33000, 16500
HK = MEK + MGK + FEK + FGK
D["K1-L4-027"] = [
    F("Der Zuschlagssatz sagt dir, wie viel Cent Gemeinkosten auf jeden Euro Einzelkosten kommen. Im Materialbereich sind die Materialeinzelkosten die Bezugsgröße.",
      "Materialgemeinkostenzuschlag gleich Materialgemeinkosten geteilt durch Materialeinzelkosten mal 100.",
      "Also 12.000 Euro geteilt durch 80.000 Euro mal 100.",
      "Das ergibt 15,00 Prozent. Auf jeden Euro Materialeinzelkosten kommen also 15 Cent Materialgemeinkosten.",
      anteil("Materialeinzelkosten", MEK, "Gemeinkosten 15 Prozent", MGK)),
    F("In der Fertigung gehst du genauso vor. Die Bezugsgröße sind hier die Fertigungseinzelkosten, also die Löhne, die du einem Produkt direkt zuordnen kannst.",
      "Fertigungsgemeinkostenzuschlag gleich Fertigungsgemeinkosten geteilt durch Fertigungseinzelkosten mal 100.",
      "Also 150.000 Euro geteilt durch 100.000 Euro mal 100.",
      "Das ergibt 150,00 Prozent. Die Gemeinkosten der Fertigung sind also anderthalbmal so hoch wie die Fertigungseinzelkosten.",
      vergleich("Fertigungsgemeinkosten", FGK, "Fertigungseinzelkosten", FEK)),
    F("Verwaltung und Vertrieb haben keine eigenen Einzelkosten. Deshalb brauchst du eine andere Bezugsgröße: die Herstellkosten, also alles aus Material und Fertigung zusammen.",
      "Herstellkosten gleich Materialeinzelkosten plus Materialgemeinkosten plus Fertigungseinzelkosten plus Fertigungsgemeinkosten.",
      "Also 80.000 plus 12.000 plus 100.000 plus 150.000 Euro.",
      "Das ergibt 342.000,00 Euro. Diese Herstellkosten sind die Basis für die Zuschläge von Verwaltung und Vertrieb.",
      summe([("Materialeinzelkosten", MEK), ("Materialgemeinkosten", MGK), ("Fertigungseinzelkosten", FEK),
             ("Fertigungsgemeinkosten", FGK)], "Herstellkosten", HK)),
    F("Jetzt setzt du die Verwaltungsgemeinkosten ins Verhältnis zu den Herstellkosten. So siehst du, wie viel Verwaltung auf jeden Euro Herstellkosten kommt.",
      "Verwaltungsgemeinkostenzuschlag gleich Verwaltungsgemeinkosten geteilt durch Herstellkosten mal 100.",
      "Also 33.000 Euro geteilt durch 342.000,00 Euro mal 100.",
      "Das ergibt gerundet 9,65 Prozent. Auf 100 Euro Herstellkosten kommen also rund 9,65 Euro Verwaltungskosten.",
      anteil("Herstellkosten", HK, "Verwaltung 9,65 Prozent", VwGK)),
    F("Beim Vertrieb gehst du genauso vor, wieder mit den Herstellkosten als Bezugsgröße.",
      "Vertriebsgemeinkostenzuschlag gleich Vertriebsgemeinkosten geteilt durch Herstellkosten mal 100.",
      "Also 16.500 Euro geteilt durch 342.000,00 Euro mal 100.",
      "Das ergibt gerundet 4,82 Prozent. Der Vertrieb belastet jeden Euro Herstellkosten also mit knapp 5 Cent.",
      anteil("Herstellkosten", HK, "Vertrieb 4,82 Prozent", VtGK)),
]

# ---------------------------------------------------------------- K1-L4-028
pE = 12000 / 40000            # 0,30 Euro je kWh
repK = 18000 + 4000 * pE      # 19.200
pR = repK / 450               # 42,6667 Euro je h
SEK_FORMEL = "Sekundäre Gemeinkosten gleich Energieumlage plus Reparaturstunden mal Verrechnungspreis der Reparatur."


def sek(stelle, kwh, h):
    e, r = kwh * pE, h * pR
    return summe([("Energieumlage", e), ("Reparaturumlage", r)], "Sekundäre Kosten " + stelle, e + r)


D["K1-L4-028"] = [
    F("Die Energie wird als Erstes umgelegt. Dafür rechnest du aus, was eine Kilowattstunde kostet, wie den Strompreis auf deiner Rechnung.",
      "Verrechnungspreis gleich primäre Gemeinkosten geteilt durch abgegebene Leistungseinheiten.",
      "Also 12.000 Euro geteilt durch 40.000 Kilowattstunden.",
      "Das ergibt 0,30 Euro pro Kilowattstunde. Mit diesem Preis berechnest du jeder Stelle ihren Stromverbrauch.",
      teilen("Kosten Energie", 12000, "€", "Abgegebene Leistung", 40000, "kWh", "Verrechnungspreis Energie", pE, "€/kWh")),
    F("Die Reparatur hat 4.000 Kilowattstunden bezogen. Diese Kosten wandern zuerst zur Reparatur, bevor sie selbst umgelegt wird.",
      "Umlage gleich bezogene Kilowattstunden mal Verrechnungspreis.",
      "Also 4.000 Kilowattstunden mal 0,30 Euro.",
      "Das ergibt 1.200,00 Euro. Diese Energiekosten trägt jetzt die Reparatur mit.",
      anteil("Kosten Energie gesamt", 12000, "An die Reparatur", 4000 * pE)),
    F("Die Reparatur hat jetzt ihre eigenen Kosten plus die Energie, die sie bekommen hat. Beides zusammen muss sie weitergeben.",
      "Gesamtkosten der Reparatur gleich primäre Gemeinkosten plus empfangene Umlage.",
      "Also 18.000 Euro plus 1.200,00 Euro.",
      "Das ergibt 19.200,00 Euro. Diesen Betrag verteilt die Reparatur gleich auf die Endkostenstellen.",
      summe([("Primäre Gemeinkosten", 18000), ("Energieumlage", 1200)], "Gesamtkosten Reparatur", repK)),
    F("Beim Stufenleiterverfahren wird nur nach hinten verrechnet, wie auf einer Treppe abwärts. Die 50 Stunden für die schon abgerechnete Energie fallen deshalb heraus.",
      "Verrechnungsmenge gleich Gesamtleistung minus Leistung an schon abgerechnete Stellen.",
      "Also 500 Stunden minus 50 Stunden.",
      "Das ergibt 450 Stunden. Nur diese Stunden gehen an die Endkostenstellen.",
      differenz("Gesamtleistung", 500, "An die Energie", 50, "Zu verrechnende Stunden", 450, "h")),
    F("Jetzt verteilst du die Gesamtkosten der Reparatur auf die Stunden, die an die Endstellen gehen. So erhältst du den Preis einer Reparaturstunde.",
      "Verrechnungspreis gleich Gesamtkosten der Reparatur geteilt durch verrechnete Stunden.",
      "Also 19.200,00 Euro geteilt durch 450 Stunden.",
      "Das ergibt gerundet 42,67 Euro pro Stunde. Für die Umlage rechnest du aber mit dem ungerundeten Wert weiter.",
      teilen("Gesamtkosten Reparatur", repK, "€", "Verrechnete Stunden", 450, "h", "Verrechnungspreis Reparatur", 42.67, "€/h")),
    F("Material bekommt Kosten aus beiden Vorkostenstellen: die Energieumlage und die Reparaturumlage. Beide rechnest du aus und zählst sie zusammen.",
      SEK_FORMEL,
      "Also 6.000 mal 0,30 Euro plus 50 mal 42,6667 Euro. Das sind 1.800,00 plus 2.133,33 Euro.",
      "Das ergibt 3.933,33 Euro. So viel sekundäre Gemeinkosten erhält die Materialstelle.",
      sek("Material", 6000, 50)),
    F("Für die Fertigung gehst du genauso vor. Sie bezieht am meisten Energie und die meisten Reparaturstunden.",
      SEK_FORMEL,
      "Also 24.000 mal 0,30 Euro plus 300 mal 42,6667 Euro. Das sind 7.200,00 plus 12.800,00 Euro.",
      "Das ergibt 20.000,00 Euro. Die Fertigung trägt damit den größten Teil der sekundären Gemeinkosten.",
      sek("Fertigung", 24000, 300)),
    F("Auch die Verwaltung bekommt beide Umlagen. Du rechnest wieder Energie plus Reparatur.",
      SEK_FORMEL,
      "Also 4.000 mal 0,30 Euro plus 60 mal 42,6667 Euro. Das sind 1.200,00 plus 2.560,00 Euro.",
      "Das ergibt 3.760,00 Euro. So viel sekundäre Gemeinkosten erhält die Verwaltung.",
      sek("Verwaltung", 4000, 60)),
    F("Zum Schluss ist der Vertrieb dran. Danach sind alle Kosten der Vorkostenstellen vollständig verteilt.",
      SEK_FORMEL,
      "Also 2.000 mal 0,30 Euro plus 40 mal 42,6667 Euro. Das sind 600,00 plus 1.706,67 Euro.",
      "Das ergibt 2.306,67 Euro. Zusammen mit den anderen Stellen sind so genau die 30.000 Euro beider Vorkostenstellen verteilt.",
      sek("Vertrieb", 2000, 40)),
]

# ---------------------------------------------------------------- K1-L4-029
GL_FORMEL = "Abgegebene Menge mal eigener Preis gleich primäre Gemeinkosten plus empfangene Menge mal Preis der anderen Stelle."
s, w = 1.0, 2.5
D["K1-L4-029"] = [
    F("Strom und Wasser beliefern sich gegenseitig, wie zwei Nachbarn, die Gefälligkeiten tauschen. Für die Stromerzeugung gilt: Was sie abgibt, muss ihre eigenen Kosten plus das bezogene Wasser decken.",
      GL_FORMEL,
      "",
      "Für die Stromerzeugung heißt das: 10.000 Kilowattstunden mal Strompreis gleich 9.000 Euro plus 400 Kubikmeter mal Wasserpreis. Noch sind beide Preise unbekannt."),
    F("Dieselbe Logik stellst du jetzt für die Wasserversorgung auf. Sie bekommt dafür Strom von der Stromerzeugung.",
      GL_FORMEL,
      "",
      "Für die Wasserversorgung heißt das: 2.000 Kubikmeter mal Wasserpreis gleich 4.000 Euro plus 1.000 Kilowattstunden mal Strompreis. Mit zwei Gleichungen bestimmst du beide Preise."),
    F("Um das System zu lösen, stellst du eine Gleichung nach einer Unbekannten um. Die Wassergleichung eignet sich dafür gut.",
      "Wasserpreis gleich 4.000 plus 1.000 mal Strompreis, das Ganze geteilt durch 2.000.",
      "",
      "Gekürzt heißt das: Wasserpreis gleich 2 plus 0,5 mal Strompreis. Diesen Ausdruck setzt du gleich in die Stromgleichung ein."),
    F("Den Ausdruck für den Wasserpreis setzt du in die Stromgleichung ein. Dann bleibt nur noch der Strompreis als Unbekannte übrig.",
      "10.000 mal Strompreis gleich 9.000 plus 400 mal, in Klammern, 2 plus 0,5 mal Strompreis.",
      "Ausmultipliziert: 10.000 mal Strompreis gleich 9.800 plus 200 mal Strompreis. Also 9.800 mal Strompreis gleich 9.800.",
      "Das ergibt einen Strompreis von 1,00 Euro pro Kilowattstunde. Darin steckt auch der Anteil des Wassers, das die Stromerzeugung bezogen hat.",
      teilen("Stromkosten mit Wasser", 9000 + 400 * 2, "€", "Kilowattstunden netto", 10000 - 200, "kWh", "Strompreis", s, "€/kWh")),
    F("Mit dem Strompreis kannst du jetzt den Wasserpreis ausrechnen. Du setzt ihn einfach in die umgestellte Wassergleichung ein.",
      "Wasserpreis gleich 2 plus 0,5 mal Strompreis.",
      "Also 2 plus 0,5 mal 1,00 Euro.",
      "Das ergibt 2,50 Euro pro Kubikmeter. Darin stecken die eigenen Wasserkosten und der bezogene Strom.",
      teilen("Wasserkosten mit Strom", 4000 + 1000 * s, "€", "Abgabe Wasser", 2000, "m³", "Wasserpreis", w, "€/m³")),
    F("Jetzt bewertest du den Strom, der an die Endkostenstellen geht, mit dem neuen Verrechnungspreis.",
      "Umlage gleich Menge an die Endkostenstellen mal Verrechnungspreis.",
      "Also 9.000 Kilowattstunden mal 1,00 Euro.",
      "Das ergibt 9.000,00 Euro. Diese Stromkosten landen bei den Endkostenstellen.",
      anteil("Strom gesamt bewertet", 10000 * s, "An Endkostenstellen", 9000 * s)),
    F("Dasselbe machst du für das Wasser. Auch hier zählt nur, was an die Endkostenstellen geht.",
      "Umlage gleich Menge an die Endkostenstellen mal Verrechnungspreis.",
      "Also 1.600 Kubikmeter mal 2,50 Euro.",
      "Das ergibt 4.000,00 Euro. Diese Wasserkosten landen bei den Endkostenstellen.",
      anteil("Wasser gesamt bewertet", 2000 * w, "An Endkostenstellen", 1600 * w)),
    F("Zum Schluss addierst du beide Umlagen. Das ist der Betrag, der insgesamt bei den Endkostenstellen ankommt.",
      "Sekundäre Gemeinkosten gleich Stromumlage plus Wasserumlage.",
      "Also 9.000,00 Euro plus 4.000,00 Euro.",
      "Das ergibt 13.000,00 Euro. Das entspricht genau den primären Kosten beider Vorkostenstellen, also 9.000 plus 4.000 Euro. Nichts geht verloren.",
      summe([("Stromumlage", 9000), ("Wasserumlage", 4000)], "Sekundäre Gemeinkosten", 13000)),
]

# ---------------------------------------------------------------- K1-L4-030
nMGK, nFGK = 50000 * 0.15, 90000 * 1.25
nHK = 50000 + nMGK + 90000 + nFGK
nVw, nVt = nHK * 0.10, nHK * 0.05
D["K1-L4-030"] = [
    F("Normal-Gemeinkosten verrechnest du mit üblichen Erfahrungssätzen, ähnlich wie eine feste Monatspauschale. Im Material ist die Basis die Materialeinzelkosten.",
      "Normal-Materialgemeinkosten gleich Materialeinzelkosten mal Normalzuschlag Material.",
      "Also 50.000 Euro mal 0,15.",
      "Das ergibt 7.500,00 Euro. So viel Materialgemeinkosten hast du mit dem Normalsatz verrechnet.",
      anteil("Materialeinzelkosten", 50000, "Normal 15 Prozent", nMGK)),
    F("Jetzt vergleichst du, was verrechnet wurde, mit dem, was tatsächlich angefallen ist. Ist das Ergebnis negativ, hast du zu wenig verrechnet.",
      "Abweichung gleich Normal-Gemeinkosten minus Ist-Gemeinkosten.",
      "Also 7.500,00 Euro minus 8.000 Euro.",
      "Das ergibt minus 500,00 Euro, also eine Unterdeckung. Im Material hast du 500 Euro zu wenig verrechnet.",
      vergleich("Normal-Gemeinkosten", nMGK, "Ist-Gemeinkosten", 8000, "Unterdeckung", nMGK - 8000)),
    F("In der Fertigung ist die Basis die Fertigungseinzelkosten. Der Normalzuschlag liegt hier bei 125 Prozent.",
      "Normal-Fertigungsgemeinkosten gleich Fertigungseinzelkosten mal Normalzuschlag Fertigung.",
      "Also 90.000 Euro mal 1,25.",
      "Das ergibt 112.500,00 Euro. Die Fertigungsgemeinkosten sind damit sogar höher als die Fertigungseinzelkosten.",
      vergleich("Normal-Gemeinkosten", nFGK, "Fertigungseinzelkosten", 90000)),
    F("Wieder vergleichst du Normal mit Ist, diesmal in der Fertigung.",
      "Abweichung gleich Normal-Fertigungsgemeinkosten minus Ist-Fertigungsgemeinkosten.",
      "Also 112.500,00 Euro minus 108.000 Euro.",
      "Das ergibt 4.500,00 Euro, also eine Überdeckung. In der Fertigung hast du mehr verrechnet, als tatsächlich angefallen ist.",
      vergleich("Normal-Gemeinkosten", nFGK, "Ist-Gemeinkosten", 108000, "Überdeckung", nFGK - 108000)),
    F("Verwaltung und Vertrieb beziehen sich auf die Herstellkosten. Dafür brauchst du die Herstellkosten mit den Normal-Gemeinkosten.",
      "Normal-Herstellkosten gleich Materialeinzelkosten plus Normal-Materialgemeinkosten plus Fertigungseinzelkosten plus Normal-Fertigungsgemeinkosten.",
      "Also 50.000 plus 7.500,00 plus 90.000 plus 112.500,00 Euro.",
      "Das ergibt 260.000,00 Euro. Das ist die Basis für die Normalzuschläge von Verwaltung und Vertrieb.",
      summe([("Materialeinzelkosten", 50000), ("Materialgemeinkosten", nMGK), ("Fertigungseinzelkosten", 90000),
             ("Fertigungsgemeinkosten", nFGK)], "Normal-Herstellkosten", nHK)),
    F("Jetzt wendest du den Verwaltungszuschlag von 10 Prozent auf die Normal-Herstellkosten an.",
      "Normal-Verwaltungsgemeinkosten gleich Normal-Herstellkosten mal 10 Prozent.",
      "Also 260.000,00 Euro mal 0,10.",
      "Das ergibt 26.000,00 Euro. So viel Verwaltungskosten hast du normal verrechnet.",
      anteil("Normal-Herstellkosten", nHK, "Verwaltung 10 Prozent", nVw)),
    F("Jetzt vergleichst du Normal mit Ist für die Verwaltung.",
      "Abweichung gleich Normal-Verwaltungsgemeinkosten minus Ist-Verwaltungsgemeinkosten.",
      "Also 26.000,00 Euro minus 24.000 Euro.",
      "Das ergibt 2.000,00 Euro, also eine Überdeckung. Die Verwaltung war günstiger als kalkuliert.",
      vergleich("Normal-Gemeinkosten", nVw, "Ist-Gemeinkosten", 24000, "Überdeckung", nVw - 24000)),
    F("Genauso gehst du beim Vertrieb vor, diesmal mit 5 Prozent auf die Normal-Herstellkosten.",
      "Normal-Vertriebsgemeinkosten gleich Normal-Herstellkosten mal 5 Prozent.",
      "Also 260.000,00 Euro mal 0,05.",
      "Das ergibt 13.000,00 Euro. So viel Vertriebskosten hast du normal verrechnet.",
      anteil("Normal-Herstellkosten", nHK, "Vertrieb 5 Prozent", nVt)),
    F("Zum Abschluss der Bereiche vergleichst du Normal mit Ist im Vertrieb.",
      "Abweichung gleich Normal-Vertriebsgemeinkosten minus Ist-Vertriebsgemeinkosten.",
      "Also 13.000,00 Euro minus 14.000 Euro.",
      "Das ergibt minus 1.000,00 Euro, also eine Unterdeckung. Im Vertrieb ist mehr angefallen, als du verrechnet hast.",
      vergleich("Normal-Gemeinkosten", nVt, "Ist-Gemeinkosten", 14000, "Unterdeckung", nVt - 14000)),
    F("Zum Schluss fasst du alle vier Abweichungen zusammen. Das Vorzeichen zeigt dir, ob du insgesamt zu viel oder zu wenig verrechnet hast.",
      "Gesamtabweichung gleich Summe der Normal-Gemeinkosten minus Summe der Ist-Gemeinkosten.",
      "Also minus 500 plus 4.500 plus 2.000 minus 1.000 Euro. Zur Kontrolle: 159.000 minus 154.000 Euro.",
      "Das ergibt 5.000,00 Euro, also insgesamt eine Überdeckung. Die Normalkalkulation hat mehr Gemeinkosten verrechnet, als tatsächlich angefallen sind.",
      vergleich("Normal-Gemeinkosten gesamt", nMGK + nFGK + nVw + nVt, "Ist-Gemeinkosten gesamt", 8000 + 108000 + 24000 + 14000,
                "Überdeckung gesamt", nMGK + nFGK + nVw + nVt - 154000)),
]

# ---------------------------------------------------------------- K1-L4-016
D["K1-L4-016"] = [
    F("Du rechnest aus, wie viel Heizung ein Quadratmeter kostet. Das ist wie der Preis pro Quadratmeter beim Teppichkauf.",
      "Kosten je Quadratmeter gleich Gesamtkosten geteilt durch Gesamtfläche.",
      "Also 3.000 Euro geteilt durch 600 Quadratmeter.",
      "Das ergibt 5,00 Euro pro Quadratmeter. Das ist deine Schlüsseleinheit für die Verteilung.",
      teilen("Heizungskosten", 3000, "€", "Fläche gesamt", 600, "m²", "Kosten je m²", 5, "€/m²")),
    F("Die Kostenstelle bekommt so viel, wie ihre Fläche mal den Preis je Quadratmeter ergibt.",
      "Gemeinkosten der Stelle gleich Fläche der Stelle mal Kosten je Quadratmeter.",
      "Also 150 Quadratmeter mal 5,00 Euro.",
      "Das ergibt 750,00 Euro. Die Stelle hat ein Viertel der Fläche und trägt deshalb ein Viertel der Heizkosten.",
      anteil("Heizungskosten gesamt", 3000, "Kostenstelle 150 m²", 750)),
]

# ---------------------------------------------------------------- K1-L4-020
D["K1-L4-020"] = [
    T("Zuerst klärst du, welche Art von Kalkulationssatz passt. Ein Zuschlagssatz in Prozent braucht Einzelkosten als Basis, die gibt es hier aber nicht.",
      "Du bildest einen Verrechnungssatz in Euro je Maschinenstunde. Die Maschinenstunden sind hier die passende Bezugsgröße."),
    F("Jetzt verteilst du die Gemeinkosten auf die Maschinenstunden. So weißt du, was eine Stunde Maschinenlaufzeit kostet.",
      "Verrechnungssatz gleich Gemeinkosten geteilt durch Maschinenstunden.",
      "Also 9.600 Euro geteilt durch 120 Stunden.",
      "Das ergibt 80,00 Euro je Maschinenstunde. Jeder Auftrag bekommt für jede Maschinenstunde 80 Euro angerechnet.",
      teilen("Gemeinkosten", 9600, "€", "Maschinenstunden", 120, "h", "Verrechnungssatz", 80, "€/h")),
]

# ---------------------------------------------------------------- K1-L4-022
D["K1-L4-022"] = [
    F("Du vergleichst die verrechneten Normalkosten mit den tatsächlichen Istkosten. Ein negatives Ergebnis heißt: Es wurde zu wenig verrechnet.",
      "Abweichung gleich Normal-Gemeinkosten minus Ist-Gemeinkosten.",
      "Also 5.000,00 Euro minus 5.880,15 Euro.",
      "Das ergibt minus 880,15 Euro. Das Minus zeigt dir, dass weniger verrechnet wurde, als tatsächlich angefallen ist.",
      vergleich("Normal-Gemeinkosten", 5000, "Ist-Gemeinkosten", 5880.15, "Abweichung", 5000 - 5880.15)),
    F("Jetzt gibst du der Abweichung ihren Namen. Die Istkosten sind höher als die Normalkosten, die Kalkulation hat also weniger gedeckt als angefallen.",
      "Sind die Istkosten höher als die Normalkosten, liegt eine Unterdeckung vor. Sind sie niedriger, liegt eine Überdeckung vor.",
      "Hier sind 5.880,15 Euro Istkosten höher als 5.000,00 Euro Normalkosten.",
      "Es liegt eine Kostenunterdeckung von 880,15 Euro vor. Diesen Betrag hat die Kalkulation nicht gedeckt.",
      vergleich("Ist-Gemeinkosten", 5880.15, "Normal-Gemeinkosten", 5000, "Unterdeckung", 880.15)),
]

if __name__ == "__main__":
    save("L4", D)
