# lernapps

Lern- und Klausurtrainer als installierbare Web-Apps (PWA). Offline nutzbar, der Fortschritt bleibt auf dem Gerät.

## KLR Sprint

Klausurtrainer für die IU-Kurse **BKLR01-01 Kosten- und Leistungsrechnung I** und **BKLR02-01 Kosten- und Leistungsrechnung II**.

- 289 Fragen im Stil der Musterklausuren: Multiple Choice (3 P), offene Aufgaben (6/8/10 P), Rechenaufgaben mit Rechenweg, Zuordnungsaufgaben
- Alle Fragen der sechs Musterklausuren mit Original-Musterlösung, der Rest aus den Kursbüchern abgeleitet
- Modi: Sprint, Blitz, Klausur-Simulation mit Notenschlüssel, Schwächentraining, Lernkarten
- Zu jeder Frage eine aufklappbare Erklärung „Für Dummies“ mit Alltagsbild und Merksatz
- Geführte Rechenwege für alle 78 Rechenaufgaben: Schritt für Schritt mit Tipp, Formel und Eingabeprüfung je Zwischenwert
- Modus „Rechentraining“ nur mit Rechenaufgaben
- Lektion für Lektion: alle Fragen einer Lektion in der Reihenfolge der Lernfassung, mit Fortsetzen nach Unterbrechung
- Lernfassung eingebaut: bei jeder Frage aufklappbar mit markierter Stelle; in der Leseansicht steht neben jedem Absatz, welche Fragen dazu gehören
- Eingebauter Taschenrechner (Taste R) mit Klammern, Prozent und Übernahme ins Antwortfeld
- Erklärvideo zu jedem der 401 Rechenschritte: Sprecherstimme, Untertitel, animierte Formel und Balkengrafik
- Wiederholung nach Leitner-System, Fortschritt pro Lektion; mit Hilfe gelöste Fragen steigen nicht auf

→ [App öffnen](https://stiegr-epic-a.github.io/lernapps/klr-sprint/)

### Auf dem iPhone installieren

Adresse in Safari öffnen, Teilen-Symbol, „Zum Home-Bildschirm“. Danach startet sie als eigenständige App und funktioniert ohne Internet.

## Aufbau

Jede App liegt in einem eigenen Ordner mit `index.html`, `manifest.webmanifest` und `sw.js`. Die Quellen von KLR Sprint liegen in `_src/klr-sprint`: Fragen (`questions_*.json`), Erklärungen, Rechenwege, Videotexte und Zuordnungen (`patch_*.json`), Lernfassung (`lernfassung.md`, zerlegt von `lf_parse.py`), Oberfläche (`app.html`). `python3 _src/klr-sprint/build.py` baut daraus `klr-sprint/index.html`.

## Hinweis zu den Inhalten

Die Fragen stuetzen sich auf die Studienskripte der IU Internationale Hochschule (BKLR01-01, BKLR02-01) und die dort veroeffentlichten Musterklausuren. Diese Materialien sind urheberrechtlich geschuetzt. Das Repository dient ausschliesslich dem eigenen Lernen; die Seiten sind fuer Suchmaschinen gesperrt (robots.txt, noindex).
