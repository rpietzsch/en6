# Vokabel-Trainer – Access 2 (Klasse 6)

**App:** https://rpietzsch.github.io/en6/

Kleine Web-App zum Vokabellernen (nur Browser, kein Server, kein Login). Fortschritt wird im Browser (`localStorage`) gespeichert.

## Lernmethode
- **Abrufen statt Lesen:** Jede Karte fragt aktiv ab (eintippen oder laut sagen + selbst bewerten), beide Richtungen.
- **Verteiltes Wiederholen:** Boxen mit 1 → 3 → 7 → 14 → 30 Tagen; Fehler springen auf Box 0 (morgen wieder).
- **Kleine Portionen:** Standard 10 neue Wörter/Tag, erst Wiederholung, dann neue Wörter.
- **Tagesrunde (~15 Min.):** fällige Wörter → neue Wörter lernen und abfragen → gemischte Abfrage → 2–3 eigene Sätze.
- **Problemwörter:** oft falsche Wörter (oder per ⭐ markierte) werden extra geübt.
- **Hören, Sprechen, Schreiben:** Aussprache per Sprachausgabe des Geräts (🔊; iPhone: Stumm-Schalter aus), Modus „Hören & Schreiben“, Antwort tippen oder laut sagen und selbst bewerten.

## Daten
`data/words.json` wurde aus einer Wortliste (PDF) abgeleitet – ukrainische Spalte ist ausgelassen:

    python3 tools/parse_wordlist.py <Wortliste.pdf>

Die Unit-Zuordnung steht nicht in der Wortliste. In der App unter ⚙️ → „Units zuordnen“ können Wörter einer Unit eingefügt werden, danach lässt sich der Lernbereich auf eine Unit beschränken.

### Access 1 festigen
`data/words_a1.json` enthält 526 Wörter aus den Lösungen der Access-1-Vocabulary-Action-Sheets (Klasse 5, Ausgabe 2014), mit Unit (`HWG 1/2`, `1.1` … `5.2`). Die VAS enthalten nur Englisch; die deutschen Übersetzungen (`tools/a1_translations.py`) sind ergänzt und sollten stichprobenartig geprüft werden. Wörter, die schon in der Access-2-Liste stehen, sind dort nicht doppelt.


## PWA
Die Seite ist installierbar (`manifest.webmanifest`, Icons in `icons/`) und läuft nach dem ersten Laden offline (`sw.js`). iPhone/iPad: in Safari teilen → „Zum Home-Bildschirm“. Bei inhaltlichen Änderungen die Version `CACHE` in `sw.js` erhöhen.

## Veröffentlichen (GitHub Pages)
Settings → Pages → Source: *Deploy from a branch* → `main` / `/ (root)`.


## Beispielsätze
`data/examples.json` enthält zu jedem Wort einen kurzen englischen Satz mit deutscher Übersetzung (Zielwort in `**…**`), die auf den neuen Lernkarten angezeigt werden. Die Sätze sind maschinell erstellt und stichprobenartig geprüft.

## Unregelmäßige Verben
`data/verbs.json` (`tools/build_verbs.py`) enthält 77 unregelmäßige Verben aus Access 1/2, `data/verb_examples.json` (`tools/build_verb_examples.py`) je einen Beispielsatz pro Form mit deutscher Übersetzung. In der App gibt es pro Verb eine **Lernkarte** (Übersetzung, drei Formen, je ein Satz) und eine **Testkarte** (1–3 Lücken aus Übersetzung, Grundform, 2. und 3. Form). Drei Modi: **Lernen** (nur Lernkarten), **Mix** (zufällig gemischt, Testkarte immer erst nach der Lernkarte), **Test** (nur Testkarten). Wiederholung nach dem 1-3-7-14-30-Tage-Plan, Fehler kommen in derselben Runde nochmal; Filter nach Mustern (alle gleich / 1.=3. / 2.=3. / alle verschieden). Die 3. Form (past participle) ist zuschaltbar: standardmäßig nur gedimmt gezeigt und nie abgefragt.

## Klasse 8 (Grammatik)
Oben auf der Startseite wechselt ein Schalter zwischen **Klasse 6** (Vokabeln, Verben) und **Klasse 8**. Für Klasse 8 gibt es Grammatik-Einheiten (`data/grammar8.json`, erzeugt mit `tools/build_grammar8.py`). Aktuell: *present perfect progressive mit for und since* – 5 Regelkarten (eigene Formulierungen) und 99 Aufgaben in acht Arten: Wörter ordnen, Verbgruppe einsetzen, for/since wählen, Tätigkeit oder Ergebnis wählen, Deutsch → Englisch übersetzen, Fehler finden, Satzhälften verbinden (for/since + Ende), Fragen bilden. Die Aufgaben sind eigenständig formuliert und lehnen sich nur thematisch an ein Übungsblatt an. Tippantworten akzeptieren Kurzformen (`'ve`, `hasn't`) und mehrere Lösungsvarianten. Wiederholung nach dem 1-3-7-14-30-Tage-Plan, Falsche Aufgaben werden für den nächsten Tag vorgemerkt. In derselben Runde kommen sie noch einmal wieder (Standard: an, die Runde wird dadurch länger, nie kürzer). Wer das in den Einstellungen ausschaltet, bekommt stattdessen eine **neue** Aufgabe angehängt (höchstens um die Hälfte), sodass die Rundenlänge nicht schrumpft. Neue Runden am selben Tag bevorzugen Aufgaben, die heute noch nicht dran waren; Filter nach Aufgabenart. Die Auswahl einer Übungsrunde ist abwechslungsreich: höchstens zwei Aufgaben derselben Art und kein Verb/Szenario doppelt.

## Deep-Links
Klasse und Übungseinheit stehen in der Adresse (`#/…`), die Browser-Zurück-Taste funktioniert, und Links lassen sich teilen:

| Link | Ziel |
|---|---|
| `#/6` · `#/8` | Startseite Klasse 6 / Klasse 8 |
| `#/6/verben` · `#/6/verben/learn` · `/mix` · `/test` | Unregelmäßige Verben: Menü bzw. direkt ein Modus |
| `#/6/access1` · `#/6/tagesrunde` · `#/6/wortliste` | Access 1 festigen · Tagesrunde · Wortliste |
| `#/8/ppp` · `#/8/ppp/learn` · `#/8/ppp/practice` | Grammatik present perfect progressive: Menü, Regeln, Üben |
| `#/einstellungen` | Einstellungen |

Ohne Adresszusatz öffnet sich die zuletzt gewählte Klasse. Neue Einheiten bekommen ihren Link über die `id` in `data/grammar8.json`.
