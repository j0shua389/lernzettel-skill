# Lernzettel – ein Claude-Skill für prüfungsnahe Lernzettel

Ein Skill für [Claude](https://claude.ai), der aus deinem Unterrichtsmaterial einen sehr guten Lernzettel macht: unterrichtstreu, fehlergeprüft, auf die Kursarbeit zugeschnitten. Er funktioniert in jedem Fach, jeder Klassenstufe und jeder Sprache. Geliefert wird immer **ein Claude Doc und ein PDF** zum Import in GoodNotes, Notability & Co.

➡️ Beispiel: [examples/beispiel-physik-kondensator.pdf](examples/beispiel-physik-kondensator.pdf)

## Was der Skill macht

- **Notizen sind das Lernmaterial.** Rangfolge: Lehrkraft > eigene Notizen/Arbeitsblätter > Buch (nur so weit im Unterricht behandelt) > Web. Was nur im Buch steht, wird weggelassen oder gelb markiert. Buchtext wird nie abgeschrieben.
- **Themen und Notizen finden.** Er nimmt die Themenliste der Lehrkraft oder deine Angaben, sucht dazu in deinen Anhängen, Projektdateien und verbundenen Diensten (Drive, Notion) und zeigt in einer Abdeckungstabelle, wo Notizen fehlen. Lücken meldet er, statt sie still zu füllen.
- **Alte Kursarbeiten und Tests auswerten.** Aus korrigierten Arbeiten liest er die Vorlieben der Lehrkraft (Randbemerkungen, Erwartungshorizont, Punkte) und deine wiederkehrenden Fehler. Daraus werden Lehrerhinweise, Fehlerfallen an der passenden Stelle, ein Abschnitt „Deine Schwachstellen“ und mehr Übungen zu genau diesen Punkten.
- **Erlaubte Hilfsmittel.** Ist eine Formelsammlung, ein Wörterbuch, ein Atlas oder ein Gesetzestext erlaubt, erstellt er einen **Hilfsmittel-Wegweiser**: was nachschlagen, was auswendig, wo es steht.
- **Fehler aufdecken.** Vor der Lieferung prüft er Pflicht und gründlich:
  - jede Rechnung mit Python nachgerechnet
  - jedes Zitat, jede Versangabe und Seitenzahl geprüft
  - Widersprüche zwischen den Quellen aufgelöst
  - eine getrennte, unabhängige Zweitprüfung des fertigen Zettels

  Fehler in deinen Notizen stehen in einem eigenen Abschnitt.
- **Nichts erfinden.** Unsicheres landet unter „Offene Fragen an die Lehrkraft“.
- **Erst das Material, dann der Zettel.** Jede Seite jeder Quelle wird abgehakt. Konventionen, Schemata, Musterlösungen und die Reihenfolge des Unterrichts werden übernommen. Seitenzahlen stammen aus deiner Ausgabe, z. B. Reclam, und werden nie geschätzt. Die Stoffgrenze („bis S. 145“) wird eingehalten.
- **Verständlich.**
  - Vorausgesetzte Grundlagen (LGS, Funktionsgraphen …) werden kurz erklärt.
  - Jeder neue Begriff und jeder Rechenschritt wird beim ersten Auftreten erklärt, mit Einheit und Zahlenbeispiel.
  - Jedes Symbol hat genau eine Bedeutung.
  - Zu jedem Vorgang gibt es eine Erklärkette.
- **Originalgrafiken.** Abbildungen aus dem Material und von verlinkten Seiten (z. B. inf-schule) werden scharf, zugeschnitten und mit Quelle übernommen. Wichtige bekommen nummerierte Markierungen mit Legende. Eigene Zeichnungen gibt es nur, wo kein Original existiert. Verlinkte Seiten werden komplett ausgewertet, Text und Bilder.
- **Höchstens ~25 Seiten** oder deine Wunschlänge, vorher eingeplant: Bilder nur so groß wie nötig, keine doppelten Grafiken, lange Programme zweispaltig, bei Bedarf schmaler Rand.
- **Saubere Grafiken.** Skizzen aus deinen Notizen werden neu gezeichnet, Achsen beschriftet, nichts überlappt. Jede PDF-Seite wird vor der Lieferung angesehen. Zu breite Formeln werden automatisch verkleinert.
- **Länge passend zum Stoff.** Kleines Thema ¼–½ Seite, großes 1–2 Seiten, gewichtet nach Prüfungsrelevanz (★★★/★★/★). Das ergibt kein Skript, aber auch keine Textwand.
- **Prüfungskompetenz.**
  - Operatoren und was sie verlangen
  - Vorgehen je Aufgabentyp
  - fertige Klausur-Formulierungen
  - Vergleichstabellen, nummerierte Schritte, neu gezeichnete Grafiken, LaTeX-Formeln
- **Aktiv lernen.** Er liefert:
  - durchgerechnete Aufgaben aus dem Unterricht
  - neue gemischte Übungen
  - einen Selbsttest (Active Recall)
  - eine Checkliste für den Prüfungstag

  Im Doc sind die Lösungen zugeklappt, im PDF stehen sie gesammelt am Ende.

## Einheitliches Farbsystem

| Etikett | Farbe | Bedeutung |
| --- | --- | --- |
| **Merke:** | blau | muss sitzen |
| **Lehrerhinweis:** | lila | von der Lehrkraft betont, angekündigt oder korrigiert |
| **Klausur-Formulierung:** | grün | fertige Satzbausteine |
| **Fehlerfalle:** | rot | typischer Fehler, auch deine eigenen aus alten Arbeiten |
| **Nur im Buch:** | gelb | nicht im Unterricht besprochen |
| **Zusatzwissen:** | grau | nicht aus deinem Material |

- Kurzmarken im Satz: `(nur Buch)` und `(Zusatz)`.
- Quellenmarken sind klein und grau, z. B. `[Notizen 12.11.]`, `[Buch S. 204]`, `[KA 1, A2b]`.
- Verweise auf erlaubte Hilfsmittel sind türkis, z. B. `[FS S. 30]`.
- Die Etiketten gibt es auf Deutsch, Englisch, Französisch und Spanisch (z. B. *Remember:*, *À retenir :*, *Recuerda:*).

## Installation

1. [`lernzettel-skill.zip`](https://github.com/j0shua389/lernzettel-skill/releases/latest/download/lernzettel-skill.zip) herunterladen (nicht entpacken).
2. In Claude (claude.ai oder Desktop-App) unter **Einstellungen → Funktionen** die **Code-Ausführung** einschalten.
3. Unter **Einstellungen → Funktionen → Skills** auf **Skill hochladen** klicken und die Zip-Datei wählen. In neueren Versionen liegt das unter **Customize → Skills**.
4. In einem neuen Chat Notizen, Fotos, Arbeitsblätter oder alte Arbeiten anhängen und fragen:

> Mach mir einen Lernzettel für die Physik-Kursarbeit am 18.12., Themen: Kondensator und elektrisches Feld. Erlaubt ist die Formelsammlung. Im Anhang sind meine Notizen und die letzte KA.

Claude erstellt das Doc (sonst eine Markdown-Datei) und das PDF zum Herunterladen. Hochgeladene Skills stehen auch in der Mobil-App zur Verfügung.

Alles läuft in Claudes Code-Umgebung: KaTeX und marked liegen im Skill bei, das PDF braucht kein Internet.

<details><summary>Andere Umgebungen (Claude Code, API)</summary>

Der Ordner funktioniert auch als Skill in Claude Code (`git clone https://github.com/j0shua389/lernzettel-skill ~/.claude/skills/lernzettel`) oder über die Skills-API. Für das PDF braucht `build_pdf.py` Python 3 und Edge, Chrome oder Chromium, sonst Playwright (`pip install playwright && playwright install chromium`).

</details>

## PDF selbst rendern

```bash
python build_pdf.py "Lernzettel Physik – Kondensator.md" --lang de --aids "FS,Buch"
```

| Option | Bedeutung |
| --- | --- |
| `--lang de\|en\|fr\|es` | Sprache der Überschrift „Lösungen“ |
| `--aids "FS,Buch"` | Quellenmarken, die mit diesen Kürzeln beginnen, werden türkis (erlaubte Hilfsmittel) |
| `--narrow` | 10 mm Rand statt Notizrand |
| `--out datei.pdf` | Zieldatei (Standard: neben der .md) |

Das Skript macht Folgendes:
- setzt ` ```latex `-Blöcke mit KaTeX
- macht aus Absätzen, die mit einem Etikett beginnen, farbige Kästen
- bettet lokale Bilder ein; `![Titel|60](bild.png)` setzt die Breite auf 60 %
- setzt Codeblöcke ab 30 Zeilen zweispaltig, verkleinert zu breite Formeln und gibt die Seitenzahl aus
- verschiebt `<details>`-Antworten in einen Lösungsteil am Ende

## English

A skill for Claude (claude.ai) that turns class notes, board work, worksheets, textbook pages and past tests into a high-quality, exam-focused study sheet, delivered as a Claude Doc plus a GoodNotes-ready PDF. It works for any subject and language:
- class notes win over the textbook
- every calculation and quote is checked
- past tests reveal the teacher's preferences and your recurring mistakes
- allowed exam aids get a lookup guide
- a consistent six-colour label system marks what is what

Install: download `lernzettel-skill.zip` from the latest release, enable code execution, then upload it under Settings → Capabilities → Skills.

## Lizenz

MIT
