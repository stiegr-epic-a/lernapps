"""Lektion 3: Kostenartenrechnung (Abschreibung, Zinsen, Material, Personal, Abgrenzung)."""
from film_common import F, T, anteil, summe, differenz, teilen, vergleich, save

D = {}

# ---------------------------------------------------------------- K1-L3-027
D["K1-L3-027"] = [
    F("Zuerst schaust du auf die Bilanz. Dort verteilst du die tatsächlich bezahlten Anschaffungskosten gleichmäßig auf die Jahre aus der Abschreibungstabelle.",
      "Bilanzielle Abschreibung gleich Anschaffungskosten geteilt durch Nutzungsdauer laut Abschreibungstabelle.",
      "Also 120.000 Euro geteilt durch 10 Jahre.",
      "Das ergibt 12.000,00 Euro pro Jahr. So viel Wertverlust zeigt die Bilanz jedes Jahr.",
      teilen("Anschaffungskosten", 120000, "€", "Nutzungsdauer Tabelle", 10, "Jahre", "Bilanzielle Abschreibung", 12000, "€/Jahr")),
    F("In der Kostenrechnung denkst du an morgen: Du willst genug verdienen, um die Anlage später neu zu kaufen. Darum nimmst du den Wiederbeschaffungswert und die realistische Nutzungsdauer.",
      "Kalkulatorische Abschreibung gleich Wiederbeschaffungswert geteilt durch tatsächliche Nutzungsdauer.",
      "Also 150.000 Euro geteilt durch 8 Jahre.",
      "Das ergibt 18.750,00 Euro pro Jahr. Nach 8 Jahren hast du so die 150.000 Euro für die neue Anlage verdient.",
      teilen("Wiederbeschaffungswert", 150000, "€", "Tatsächliche Nutzung", 8, "Jahre", "Kalkulatorische Abschreibung", 18750, "€/Jahr")),
    F("Jetzt legst du beide Werte nebeneinander. Um wie viel liegt die Kostenrechnung über der Bilanz?",
      "Unterschiedsbetrag gleich kalkulatorische Abschreibung minus bilanzielle Abschreibung.",
      "Also 18.750,00 Euro minus 12.000,00 Euro.",
      "Das ergibt 6.750,00 Euro pro Jahr. Um diesen Betrag setzt die Kostenrechnung jedes Jahr höhere Abschreibungen an als die Bilanz.",
      vergleich("Kalkulatorische Abschreibung", 18750, "Bilanzielle Abschreibung", 12000, "Unterschiedsbetrag", 6750)),
    T("Zum Schluss ordnest du ein: Sind das Grundkosten, Anderskosten oder Zusatzkosten? Und welcher Betrag geht in die Kostenrechnung?",
      "Es sind Anderskosten, denn dem Aufwand steht ein Kostenbetrag in anderer Höhe gegenüber. In die Kostenrechnung gehen 18.750,00 Euro statt 12.000,00 Euro."),
]

# ---------------------------------------------------------------- K1-L3-028
D["K1-L3-028"] = [
    F("Eine Maschine verliert jedes Jahr an Wert, wie ein Auto. Über die ganze Nutzungsdauer ist im Schnitt nur etwa die Hälfte ihres Werts als Kapital gebunden.",
      "Durchschnittswert gleich Anschaffungswert plus Restwert, das Ganze geteilt durch 2.",
      "Also 200.000 Euro plus 0 Euro, geteilt durch 2.",
      "Das ergibt 100.000,00 Euro. Mit diesem Durchschnittswert setzt du die Maschine im betriebsnotwendigen Vermögen an.",
      anteil("Anschaffungswert Maschine", 200000, "Durchschnittswert", 100000)),
    F("Vorräte und Forderungen binden ebenfalls Kapital, solange sie im Lager liegen oder noch nicht bezahlt sind. Du setzt sie mit ihrem Durchschnittsbestand voll an.",
      "Umlaufvermögen gleich durchschnittliche Vorräte plus durchschnittliche Forderungen.",
      "Also 60.000 Euro plus 40.000 Euro.",
      "Das ergibt 100.000,00 Euro. Das Grundstück nutzt sich nicht ab und kommt gleich mit vollen 150.000 Euro dazu.",
      summe([("Vorräte", 60000), ("Forderungen", 40000)], "Umlaufvermögen", 100000)),
    F("Jetzt addierst du alles, was der Betrieb zum Arbeiten braucht: die Maschine, das Grundstück und das Umlaufvermögen.",
      "Betriebsnotwendiges Vermögen gleich Maschine zum Durchschnittswert plus Grundstück plus Umlaufvermögen.",
      "Also 100.000,00 Euro plus 150.000 Euro plus 100.000,00 Euro.",
      "Das ergibt 350.000,00 Euro. So viel Vermögen ist im Betrieb gebunden.",
      summe([("Maschine Durchschnitt", 100000), ("Grundstück", 150000), ("Umlaufvermögen", 100000)],
            "Betriebsnotwendiges Vermögen", 350000)),
    F("Manches Kapital bekommst du zinsfrei, zum Beispiel Anzahlungen von Kunden oder Lieferantenkredite. Dafür darfst du keine Zinsen verrechnen, deshalb sammelst du es als Abzugskapital.",
      "Abzugskapital gleich Kundenanzahlungen plus Lieferantenkredite.",
      "Also 20.000 Euro plus 30.000 Euro.",
      "Das ergibt 50.000,00 Euro. Dieses Kapital kostet dich keine Zinsen.",
      summe([("Kundenanzahlungen", 20000), ("Lieferantenkredite", 30000)], "Abzugskapital", 50000)),
    F("Nur das Kapital, das nach Abzug der zinsfreien Mittel übrig bleibt, wird verzinst. Du ziehst also das Abzugskapital ab.",
      "Betriebsnotwendiges Kapital gleich betriebsnotwendiges Vermögen minus Abzugskapital.",
      "Also 350.000,00 Euro minus 50.000,00 Euro.",
      "Das ergibt 300.000,00 Euro. Auf genau dieses Kapital rechnest du gleich die kalkulatorischen Zinsen.",
      differenz("Betriebsnotwendiges Vermögen", 350000, "Abzugskapital", 50000, "Betriebsnotwendiges Kapital", 300000)),
    F("Zum Schluss fragst du: Was würde dir dieses Kapital woanders an Zinsen bringen? Diesen Betrag verrechnest du als Kosten.",
      "Kalkulatorische Zinsen gleich betriebsnotwendiges Kapital mal Zinssatz.",
      "Also 300.000,00 Euro mal 0,06, das sind 6 Prozent.",
      "Das ergibt 18.000,00 Euro pro Jahr. Diese kalkulatorischen Zinsen gehen als Kosten in die Kostenrechnung ein.",
      anteil("Betriebsnotwendiges Kapital", 300000, "Zinsen 6 Prozent", 18000)),
]

# ---------------------------------------------------------------- K1-L3-029
D["K1-L3-029"] = [
    F("Zuerst schaust du, wie viel Süßungsmittel im Mai insgesamt zur Verfügung stand. Das ist wie ein Vorratsschrank: was schon drin war plus alles, was dazukam.",
      "Verfügbare Menge gleich Anfangsbestand plus Zugänge.",
      "Also 200 Kilogramm plus 300 Kilogramm plus 500 Kilogramm.",
      "Das ergibt 1.000 Kilogramm. So viel Material stand im Mai insgesamt bereit.",
      summe([("Anfangsbestand", 200), ("Zugang 1", 300), ("Zugang 2", 500)], "Verfügbare Menge", 1000, "kg")),
    F("Was am Monatsende noch im Lager liegt, wurde nicht verbraucht. Der Rest ist dein Verbrauch.",
      "Verbrauch gleich Anfangsbestand plus Zugänge minus Inventurbestand.",
      "Also 1.000 Kilogramm minus 250 Kilogramm.",
      "Das ergibt 750 Kilogramm. So viel Süßungsmittel wurde im Mai verbraucht.",
      differenz("Verfügbare Menge", 1000, "Inventurbestand", 250, "Verbrauch", 750, "kg")),
    F("Für den gewogenen Durchschnittspreis brauchst du den Wert aller Mengen. Dafür nimmst du jede Lieferung mal ihren Preis und zählst alles zusammen.",
      "Gesamtwert gleich Summe aus Menge mal Preis für jede Lieferung.",
      "Also 200 mal 4,00 Euro plus 300 mal 4,60 Euro plus 500 mal 4,20 Euro. Das sind 800 plus 1.380 plus 2.100 Euro.",
      "Das ergibt 4.280,00 Euro. So viel ist das gesamte verfügbare Material wert.",
      summe([("Anfangsbestand", 200 * 4.0), ("Zugang 1", 300 * 4.6), ("Zugang 2", 500 * 4.2)], "Gesamtwert", 4280)),
    F("Jetzt teilst du den Gesamtwert durch die Gesamtmenge. Jede Lieferung zählt dabei so stark, wie sie Kilogramm mitbringt, deshalb heißt der Preis gewogen.",
      "Durchschnittspreis gleich Gesamtwert geteilt durch Gesamtmenge.",
      "Also 4.280,00 Euro geteilt durch 1.000 Kilogramm.",
      "Das ergibt 4,28 Euro pro Kilogramm. Das ist der durchschnittliche Preis für jedes Kilogramm im Mai.",
      teilen("Gesamtwert", 4280, "€", "Gesamtmenge", 1000, "kg", "Durchschnittspreis", 4.28, "€/kg")),
    F("Die Materialkosten sind der Verbrauch, bewertet mit dem Durchschnittspreis. Jedes verbrauchte Kilogramm kostet also gleich viel.",
      "Materialkosten gleich Verbrauchsmenge mal Durchschnittspreis.",
      "Also 750 Kilogramm mal 4,28 Euro pro Kilogramm.",
      "Das ergibt 3.210,00 Euro. Der Rest des Gesamtwerts steckt im Endbestand von 250 Kilogramm.",
      anteil("Gesamtwert Material", 4280, "Verbrauch 750 Kilogramm", 3210)),
    F("Fifo heißt first in, first out, wie im Supermarktregal: Die älteste Ware geht zuerst raus. Du gehst die Liste von oben nach unten durch, bis 750 Kilogramm erreicht sind.",
      "Verbrauch zuerst aus dem Anfangsbestand, dann aus Zugang 1, dann aus Zugang 2.",
      "Also 200 mal 4,00 Euro plus 300 mal 4,60 Euro plus 250 mal 4,20 Euro. Das sind 800 plus 1.380 plus 1.050 Euro.",
      "Das ergibt 3.230,00 Euro. Das ist etwas mehr als beim Durchschnittspreis, weil die teure Lieferung zu 4,60 Euro komplett verbraucht wird.",
      summe([("Anfangsbestand 200 kg", 800), ("Zugang 1 300 kg", 1380), ("Zugang 2 250 kg", 1050)], "Materialkosten Fifo", 3230)),
    F("Lifo heißt last in, first out, wie bei einem Stapel Teller: Der zuletzt aufgelegte wird zuerst genommen. Du gehst die Liste also von unten nach oben durch.",
      "Verbrauch zuerst aus Zugang 2, dann aus Zugang 1, dann aus dem Anfangsbestand.",
      "Also 500 mal 4,20 Euro plus 250 mal 4,60 Euro. Das sind 2.100 plus 1.150 Euro.",
      "Das ergibt 3.250,00 Euro. Hier ist der Verbrauch am teuersten, weil der günstige Anfangsbestand zu 4,00 Euro im Lager bleibt.",
      summe([("Zugang 2 500 kg", 2100), ("Zugang 1 250 kg", 1150)], "Materialkosten Lifo", 3250)),
]

# ---------------------------------------------------------------- K1-L3-030
D["K1-L3-030"] = [
    F("Der Lohn gilt pro Stunde, die Zeit ist in Sekunden angegeben. Damit beides zusammenpasst, rechnest du zuerst aus, wie viele Geräte der Mitarbeiter in einer Stunde schafft.",
      "Geräte je Stunde gleich 3.600 Sekunden geteilt durch Sekunden je Gerät.",
      "Also 3.600 Sekunden geteilt durch 90 Sekunden.",
      "Das ergibt 40 Geräte pro Stunde. Alle 90 Sekunden ist ein Gerät fertig montiert.",
      teilen("Sekunden je Stunde", 3600, "s", "Sekunden je Gerät", 90, "s", "Geräte je Stunde", 40, "Stück")),
    F("Den Stundenlohn verteilst du auf die 40 Geräte, die in dieser Stunde entstehen. So siehst du, wie viel Lohn in einem einzelnen Gerät steckt.",
      "Fertigungslohn je Gerät gleich Stundenlohn geteilt durch Geräte je Stunde.",
      "Also 24,00 Euro geteilt durch 40 Geräte.",
      "Das ergibt 0,60 Euro pro Gerät. Das ist der Fertigungslohn, der direkt in jedem Gerät steckt.",
      teilen("Stundenlohn", 24, "€", "Geräte je Stunde", 40, "Stück", "Fertigungslohn je Gerät", 0.6, "€/Stück")),
    F("Der Arbeitgeber zahlt zusätzlich zum Lohn einen Anteil an die Sozialversicherung. Den rechnest du als Prozentsatz vom Lohn.",
      "Sozialkosten gleich Fertigungslohn mal 20 Prozent.",
      "Also 0,60 Euro mal 0,20.",
      "Das ergibt 0,12 Euro pro Gerät. So viel Sozialabgaben zahlt der Arbeitgeber zusätzlich für jedes Gerät.",
      anteil("Fertigungslohn je Gerät", 0.6, "Sozialkosten 20 Prozent", 0.12)),
    T("Jetzt begründest du, ob die Sozialkosten einem Gerät direkt zugerechnet werden können. Schau dafür, woran sie hängen.",
      "Die Sozialkosten hängen direkt am Fertigungslohn, und der ist Einzelkosten. Deshalb sind auch die gesetzlichen Sozialkosten Einzelkosten."),
    F("Lohn und Sozialkosten zusammen sind die Personalkosten, die ein Gerät direkt verursacht. Du zählst also beides zusammen.",
      "Personaleinzelkosten je Gerät gleich Fertigungslohn plus Sozialkosten.",
      "Also 0,60 Euro plus 0,12 Euro.",
      "Das ergibt 0,72 Euro pro Gerät. So viel Personalkosten verursacht jedes Gerät direkt.",
      summe([("Fertigungslohn", 0.6), ("Sozialkosten", 0.12)], "Personaleinzelkosten", 0.72)),
    F("Zum Schluss rechnest du auf den ganzen Auftrag hoch. Was für ein Gerät gilt, gilt hier 5.000 Mal.",
      "Personaleinzelkosten des Auftrags gleich Menge mal Personaleinzelkosten je Gerät.",
      "Also 5.000 Geräte mal 0,72 Euro.",
      "Das ergibt 3.600,00 Euro. Davon sind 3.000 Euro Fertigungslohn und 600 Euro Sozialkosten.",
      summe([("Fertigungslohn", 5000 * 0.6), ("Sozialkosten", 5000 * 0.12)], "Personaleinzelkosten Auftrag", 3600)),
]

# ---------------------------------------------------------------- K1-L3-004
D["K1-L3-004"] = [
    F("Zuerst schaust du zum Vergleich, was in der Bilanz abgeschrieben würde. Das ist nicht gesucht, hilft dir aber, die falsche Antwort zu erkennen.",
      "Bilanzielle Abschreibung gleich Anschaffungswert geteilt durch Nutzungsdauer laut Abschreibungstabelle.",
      "Also 30.000 Euro geteilt durch 6 Jahre.",
      "Das ergibt 5.000,00 Euro pro Jahr. Diesen Wert solltest du nicht ankreuzen, er gehört in die Bilanz.",
      teilen("Anschaffungswert", 30000, "€", "Nutzungsdauer Tabelle", 6, "Jahre", "Bilanzielle Abschreibung", 5000, "€/Jahr")),
    F("In der Kostenrechnung willst du so viel verdienen, dass du den Wagen später neu kaufen kannst. Deshalb nimmst du den Wiederbeschaffungswert und die geschätzte tatsächliche Nutzungsdauer.",
      "Kalkulatorische Abschreibung gleich Wiederbeschaffungswert geteilt durch tatsächliche Nutzungsdauer.",
      "Also 36.000 Euro geteilt durch 4 Jahre.",
      "Das ergibt 9.000,00 Euro pro Jahr. Das ist der gesuchte kalkulatorische Abschreibungsbetrag.",
      teilen("Wiederbeschaffungswert", 36000, "€", "Tatsächliche Nutzung", 4, "Jahre", "Kalkulatorische Abschreibung", 9000, "€/Jahr")),
]

# ---------------------------------------------------------------- K1-L3-005
D["K1-L3-005"] = [
    F("Der Lohn gilt pro Stunde, die Zeit ist in Sekunden angegeben. Als Zwischenschritt rechnest du aus, was eine Minute Arbeit kostet.",
      "Lohn je Minute gleich Stundenlohn geteilt durch 60.",
      "Also 15 Euro geteilt durch 60 Minuten.",
      "Das ergibt 0,25 Euro pro Minute. Jede Arbeitsminute kostet also 25 Cent.",
      teilen("Stundenlohn", 15, "€", "Minuten je Stunde", 60, "min", "Lohn je Minute", 0.25, "€/min")),
    F("80 Sekunden sind 80 Sechzigstel einer Minute. Diesen Zeitanteil nimmst du mal den Lohn je Minute.",
      "Fertigungslohn gleich Lohn je Minute mal Sekunden geteilt durch 60.",
      "Also 0,25 Euro mal 80 geteilt durch 60.",
      "Das ergibt gerundet 0,33 Euro pro Stück. Probe: In einer Stunde schafft er 45 Stück, und 15 Euro geteilt durch 45 ergibt ebenfalls 0,33 Euro.",
      teilen("Stundenlohn", 15, "€", "Produkte je Stunde", 3600 / 80, "Stück", "Fertigungslohn je Stück", 0.33, "€/Stück")),
]

# ---------------------------------------------------------------- K1-L3-008
D["K1-L3-008"] = [
    T("Bei Kosten zählt, wann eine Leistung genutzt wird, nicht wann du zahlst. Wie beim Jahresabo fürs Fitnessstudio: bezahlt im Januar, genutzt das ganze Jahr.",
      "Die Prämie sichert das ganze Jahr ab. Deshalb bekommt jeder Monat, also auch der März, ein Zwölftel davon."),
    F("Jetzt verteilst du die Jahresprämie gleichmäßig auf zwölf Monate.",
      "Kosten im März gleich Jahresprämie geteilt durch 12.",
      "Also 12.000 Euro geteilt durch 12 Monate.",
      "Das ergibt 1.000,00 Euro. Diesen Betrag erfasst du im März als Kosten, obwohl im März gar nichts gezahlt wurde.",
      teilen("Jahresprämie", 12000, "€", "Monate", 12, "Monate", "Kosten je Monat", 1000, "€/Monat")),
]

# ---------------------------------------------------------------- K1-L3-012
D["K1-L3-012"] = [
    F("Leistungen sind die Erträge aus dem eigentlichen Betriebszweck. Neutrale Erträge, zum Beispiel Zinsen aus Wertpapieren, gehören nicht dazu.",
      "Leistungen gleich Erträge minus neutrale Erträge.",
      "Also 500.000 Euro minus 8.000 Euro.",
      "Das ergibt 492.000,00 Euro. Das sind die Leistungen aus dem eigentlichen Betrieb.",
      differenz("Erträge", 500000, "Neutrale Erträge", 8000, "Leistungen", 492000)),
    F("Bei den Aufwendungen gehst du genauso vor: Du ziehst die neutralen Aufwendungen ab, also alles, was nichts mit dem Betriebszweck zu tun hat.",
      "Grundkosten gleich Aufwendungen minus neutrale Aufwendungen.",
      "Also 470.000 Euro minus 3.000 Euro.",
      "Das ergibt 467.000,00 Euro. Diese Grundkosten stehen in der Buchhaltung und in der Kostenrechnung in gleicher Höhe.",
      differenz("Aufwendungen", 470000, "Neutrale Aufwendungen", 3000, "Grundkosten", 467000)),
    F("Zu den Grundkosten kommen die Zusatzkosten. Ihnen steht in der Gewinn- und Verlustrechnung kein Aufwand gegenüber, zum Beispiel einem kalkulatorischen Unternehmerlohn.",
      "Kosten gleich Grundkosten plus Zusatzkosten.",
      "Also 467.000,00 Euro plus 20.000 Euro.",
      "Das ergibt 487.000,00 Euro. Das sind die gesamten Kosten der Periode.",
      summe([("Grundkosten", 467000), ("Zusatzkosten", 20000)], "Kosten", 487000)),
    F("Jetzt stellst du Leistungen und Kosten gegenüber. Was übrig bleibt, ist das Ergebnis des eigentlichen Betriebs.",
      "Betriebsergebnis gleich Leistungen minus Kosten.",
      "Also 492.000,00 Euro minus 487.000,00 Euro.",
      "Das ergibt 5.000,00 Euro. Das ist das Betriebsergebnis, also der Erfolg aus der eigentlichen Betriebstätigkeit.",
      differenz("Leistungen", 492000, "Kosten", 487000, "Betriebsergebnis", 5000)),
]

# ---------------------------------------------------------------- K1-L3-014
D["K1-L3-014"] = [
    F("Zuerst addierst du, was insgesamt im Lager zur Verfügung stand: den Anfangsbestand plus alle Zugänge.",
      "Verfügbare Menge gleich Anfangsbestand plus Zugänge.",
      "Also 1.200 Kilogramm plus 4.300 Kilogramm.",
      "Das ergibt 5.500 Kilogramm. So viel Material war in der Periode verfügbar.",
      summe([("Anfangsbestand", 1200), ("Lagerzugänge", 4300)], "Verfügbare Menge", 5500, "kg")),
    F("Was am Ende noch im Lager liegt, wurde nicht verbraucht. Das ziehst du ab, wie beim Kühlschrank: Was noch drin ist, wurde nicht gegessen.",
      "Verbrauch gleich Anfangsbestand plus Zugänge minus Inventurbestand.",
      "Also 5.500 Kilogramm minus 900 Kilogramm.",
      "Das ergibt 4.600 Kilogramm. Das ist die Materialverbrauchsmenge der Periode.",
      differenz("Verfügbare Menge", 5500, "Endbestand Inventur", 900, "Verbrauch", 4600, "kg")),
]

if __name__ == "__main__":
    save("L3", D)
