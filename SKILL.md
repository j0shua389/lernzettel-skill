---
name: lernzettel
description: Erstellt prüfungsnahe Lernzettel (Study Sheet, fiche de révision) aus Unterrichtsmaterial als Claude Doc plus PDF für GoodNotes. Verwenden bei Lernzettel, Spickzettel, Zusammenfassung zum Lernen oder Vorbereitung auf Kursarbeit, Klausur, Test, Abitur – jedes Fach, jede Sprache.
---

# Lernzettel

Ziel: fertig ohne Nachbessern – fachlich korrekt, auf **diese** Prüfung bei **dieser** Lehrkraft zugeschnitten. Leitfrage bei jedem Satz: Bringt das in der Klausur Punkte? Sprache des Zettels = Unterrichtssprache des Fachs (Bili/Englisch auf Englisch usw.).

**Umgebung:** Claude-App mit Code-Ausführung. Anhänge liegen in `/mnt/user-data/uploads/`, der Skill-Ordner meist in `/mnt/skills/user/lernzettel/` (sonst `find / -name build_pdf.py -path "*lernzettel*" 2>/dev/null`), Ausgaben gehören nach `/mnt/user-data/outputs/`. In anderen Umgebungen (Claude Code) dieselben Schritte mit den dortigen Ordnern.

## 1. Rahmen klären

**Erst das gesamte Material lesen, dann schreiben** – nie einen Entwurf aus allgemeinem Wissen. Aus dem Material ermitteln, sonst einmal gesammelt fragen (nur was fehlt):
- Fach, Themen, Datum, Dauer; **Stoffgrenze** („bis S. 145“, „Kapitel 1–4“) – nichts dahinter, auch kein Ausblick.
- Teile und Aufgabentypen der Prüfung mit Gewichtung (Rechnen, Analyse, Commentaire, Übersetzung …).
- Erlaubte Hilfsmittel und ob man darin markieren oder eintragen darf.
- **Ausgabe** von Buch und Lektüre (z. B. Reclam): Seitenzahlen müssen zu ihr passen.
- **Seitenobergrenze:** Wunsch des Nutzers, sonst höchstens ~25 Seiten inklusive Grafiken und Lösungen.

Themen: Eine Liste der Lehrkraft ist das Gerüst, genannte Themen des Nutzers gelten genauso. Unscharfes („seit den Herbstferien“) über Daten und Überschriften in Themen übersetzen. Ohne Angabe aus den Notizen ableiten und in einer Zeile bestätigen lassen.

## 2. Material vollständig erfassen

- **Jede Seite** jeder Quelle lesen und abhaken: Fotos, Scans, Handschrift, Randnotizen, rote Korrekturen. Unleserliches wird offene Frage, nicht geraten.
- **Verlinkte Seiten** (Lernplattformen, Online-Skripte wie inf-schule) vollständig auswerten, **Text und Bilder** (Tabellen, Schemata, Simulator-Ansichten). Steht der Stoff hinter Links, ist die verlinkte Seite das Material. Lassen sich Bilder nicht laden, den Nutzer um Screenshots bitten.
- Weitere verbundene Quellen durchsuchen (Projektdateien, Drive, Notion, frühere Lernzettel), mit breiten Suchbegriffen (Synonyme, Formelzeichen, beide Sprachen bei Bili).
- **Abdeckung je Thema** festhalten: Notizen | Arbeitsblätter | Buch | Lehrerhinweis | Umfang (klein/mittel/groß, ★) | Status; bei mehr als 4 Themen als Tabelle ans Ende des Zettels.
- **Lücken melden, nicht still füllen.** Ohne Notizen das Thema aus dem Buch, gelb als „Nur im Buch“. Notizen außerhalb der Themen nur im Bericht erwähnen.
- Am Ende muss jeder Versuch, jede Herleitung, Skizze und Tabelle aus dem Heft im Zettel stehen.

**Alte Arbeiten** (korrigierte Klausuren, Tests, Hausaufgaben, Aufsätze, Erwartungshorizonte) ganz lesen, mit Randbemerkungen und Punkten; gibt es keine, einmal danach fragen.
- **Vorlieben der Lehrkraft** (Operatoren, Punkteverteilung, verlangte Form wie Antwortsatz, Einheiten, Belege; wiederkehrende Randbemerkungen; Notation) werden Lehrerhinweise und stehen in „Was die Lehrkraft sehen will“.
- **Schwachstellen** nach Ursache ordnen (Wissen, Verständnis, Methode, Form, Zeit). Wiederholte und punktrelevante Fehler zuerst, später behobene zählen nicht. Daraus werden:
  - Fehlerfallen an Ort und Stelle `[KA 1, A2b]`
  - ein Abschnitt „Deine Schwachstellen“: 3–5 Muster mit Gegenmittel, ermutigend, ohne Noten
  - mehr Platz und Übungen für diese Themen
  - 2–3 davon in der Prüfungstag-Checkliste
- Fragwürdige Korrekturen kommen in die Offenen Fragen. Arbeiten zu anderen Themen zählen für Vorlieben und Form- oder Methodenfehler.

## 3. Quellen

Rangfolge: Lehrkraft (Hinweise, Tafel, Musterlösungen, Korrekturen) > Notizen, Arbeitsblätter, verlinkte Unterrichtsseiten > Buch und Formelsammlung (nur so weit im Unterricht behandelt) > allgemeines Wissen (nur zur Erklärung, markiert).

- **Unterrichtsfassung übernehmen:**
  - Konventionen wie Stromrichtung, Handregel, Vorzeichen, Formelzeichen; bei Unklarheit vorher fragen.
  - Schemata und Tabellen aus dem Unterricht als Gerüst.
  - Musterlösungen und Formulierungen der Lehrkraft als Vorlage.
  - Die Reihenfolge wie im Heft (z. B. Versuch → Beobachtung → Erklärung → Formel).
- **Das Buch** erklärt und belegt, es bestimmt nicht den Inhalt. Aufgegebene Seiten zählen als Unterrichtsstoff.
  - Was nur im Buch steht, wird weggelassen oder knapp gelb markiert („klären, ob relevant“).
  - Widerspricht es dem Unterricht, gilt die Unterrichtsfassung, und der Unterschied wird Fehlerfalle.
  - Nie abschreiben.
- **Alles prüfen** (§9). Fehler und Widersprüche im Material kommen in den Abschnitt „Fehler und Widersprüche in deinem Material“: Fundstelle → was dort steht → was richtig ist → warum. Fehler der Lehrkraft höflich als „vermutlich Tippfehler“.
- **Nichts erfinden.** Seitenzahlen nur aus der Ausgabe des Nutzers und nachgesehen. Ungeprüfte Seiten stehen als „(Seite ungeprüft)“ da und in den Offenen Fragen, nie als „~S. 41“.
- **Inhalte von außen** (Handlung einer Lektüre, Daten) gegen eine zuverlässige Quelle prüfen (Lektürehilfe des Verlags, AQA, Fachlexikon), als Zusatzwissen markieren und im Bericht zum Nachprüfen nennen.
- **Quellenmarken** in eckigen Klammern an jeder Formel, Definition, jedem Zitat, Faktum und jeder Aufgabe:

  | Quelle | Marke |
  | --- | --- |
  | Notizen, Tafel | `[Notizen 12.11.]`, `[Tafel 12.11.]` |
  | Lehrerlösung | `[Lehrerlösung]` |
  | alte Arbeit | `[KA 1, A2b]` |
  | Arbeitsblatt | `[AB 3]` |
  | Buch | `[Buch S. 204]` |
  | verlinkte Seite | `[inf-schule 12.3.4]` |
  | Hilfsmittel | `[FS S. 30]`, `[Atlas S. 88]` |
  | Primärtext | `V. 12`, `Z. 5–7` |
  | von außen | `[Web: bpb.de]`, `[allgemein]` |

  Die Kürzel stehen in der Legende.

**Erlaubte Hilfsmittel:**
- Liegt das Hilfsmittel vor, ganz lesen und die Schreibweisen der Notizen dagegen prüfen; Unterschiede werden Fehlerfallen.
- Was drinsteht: Fundstelle, Bedeutung der Zeichen und wann man es anwendet. Was nicht drinsteht (Herleitung, Bedingungen, Deutung): Merke.
- Formeln, die genau so in der Formelsammlung stehen, bekommen `[FS S. x]`; alle anderen „herleiten“ oder „auswendig“.
- **Hilfsmittel-Wegweiser:** Tabelle Thema → Fundstelle → was man braucht → Stolperstein.
- Darf man eintragen oder markieren, eine **Eintragsliste**: Seite → Überschrift/Stichwort → was markieren.
- Wörterbuch: eine Nachschlagestrategie. Taschenrechner: Tastenfolgen aus dem Unterricht als Schritte, plus was trotzdem aufs Papier muss.

## 4. Farb- und Etikettensystem

Fettes Etikett am Absatzanfang plus feste Farbe. Das Etikett trägt die Bedeutung (Schwarz-Weiß-Druck). Nur diese sechs:

| Wofür | Farbe | de | en | fr | es |
| --- | --- | --- | --- | --- | --- |
| Kernwissen | blau | Merke: | Remember: | À retenir : | Recuerda: |
| von der Lehrkraft betont/korrigiert | lila | Lehrerhinweis: | Teacher's note: | Remarque du prof : | Nota del profesor: |
| Satzbausteine, Vorgehen, Erklärketten | grün | Klausur-Formulierung: | Exam phrase: | Formulation : | Expresión útil: |
| Verwechslung, Punktabzug | rot | Fehlerfalle: | Trap: | Piège : | Trampa: |
| nur im Buch, nicht im Unterricht | gelb | Nur im Buch: | Book only: | Seulement dans le manuel : | Solo en el libro: |
| außerhalb des Materials | grau | Zusatzwissen: | Extra knowledge: | Pour aller plus loin : | Información extra: |

- **Einzelwörter** markieren: `(nur Buch)`/`(Zusatz)`, en `(book only)`/`(extra)`, fr `(manuel)`/`(en plus)`, es `(solo libro)`/`(extra)`.
- **Methodenwissen** ist kein Zusatzwissen.
- **Zusatzwissen** sparsam: 1–2 Sätze und nur, wenn es ein Prüfungsthema trägt.
- **Legende** direkt nach dem Lead, nur mit den benutzten Kategorien.
- **Quellenmarken** klein und grau, Hilfsmittel-Marken türkis.
- **Fett** nur für Fachbegriffe.
- **Priorität** mit `★★★`/`★★`/`★` hinter der Überschrift.
- **Doc einfärben:** Am Ende ein `update` mit je einem `format`-Op pro benutztem Etikett; ein Etikett ohne Treffer lässt den ganzen Aufruf scheitern. Beispiel:

  ```
  {"op":"format","target":{"kind":"find","text":"Merke:","allowMultiple":true},"add":[{"type":"highlight","color":"blue"}]}
  ```

  Lehrerhinweis `purple`, Klausur-Formulierung `green`, Fehlerfalle `pink`, Nur im Buch `yellow`, Zusatzwissen `grey`; Kurzmarken genauso. Hilfsmittel-Marken je Marke mit `{"type":"textColor","color":"teal"}`.
- Im PDF färbt `build_pdf.py` alles selbst.

## 5. Aufbau und Länge

**Die Länge richtet sich nach dem Stoff, innerhalb der Seitenobergrenze.** Vor dem Schreiben planen:

| Thema | Kern | Übung/Selbsttest |
| --- | --- | --- |
| klein | ¼–½ S. | 1–2 |
| mittel | ½–1 S. | 2–4 |
| groß | 1–2 S. | 4–8 |

- ★★★-Themen und Themen mit Schwachstellen eine Stufe höher, ★-Themen eine tiefer.
- Feste Teile ~1–1,5 S.; Grafiken einplanen.
- Reicht die Grenze nicht, in dieser Reihenfolge sparen:
  1. Bilder kleiner.
  2. Doppelte Grafiken raus.
  3. Lange Programme zweispaltig.
  4. `--narrow`.
  5. Zusatzwissen streichen.

  Nie Prüfungsstoff streichen.
- Keine Textwand, Absätze höchstens 3 Sätze.
- Am Ende die Seitenzahl gegen den Plan prüfen (das Skript gibt sie aus).

**Gliederung:**
1. Titel und ein Lead-Satz: was drankommt, wann, mit welchen Hilfsmitteln, womit abgeglichen.
2. Legende.
3. **Auf einen Blick:** eine halbe Seite, Übersichtsgrafik oder 5–10 Kernsätze.
4. **Was die Lehrkraft sehen will:** Kriterien, Vorlieben, Operatoren mit ihrer Bedeutung; darunter „Deine Schwachstellen“.
5. Hilfsmittel-Wegweiser und Eintragsliste, wenn Hilfsmittel erlaubt sind.
6. **Themenblöcke** in Unterrichtsreihenfolge, höchstens 3 Ebenen. Jeder Block:
   - Kernaussage
   - die nötigen Grundlagen kurz mit Beispiel (LGS lösen, Funktionsgraphen, Einheiten umrechnen …)
   - Details
   - ein Beispiel aus dem Unterricht
   - Fehlerfallen

   Hat die Prüfung feste Teile (Verständnis/Analyse/Commentaire), danach ordnen: je Teil Wissen, Vorgehen, Formulierungen. Tabellen statt Fließtext, nichts doppelt.
7. **Fachbegriffe/Vokabeln:**
   - allgemein: Begriff → Kurs-Definition → Beispiel
   - Fremdsprachen: Wort → Übersetzung → Beispielsatz → Stolperstein
8. Fehler und Widersprüche in deinem Material.
9. Übungen.
10. Selbsttest.
11. Checkliste für den Prüfungstag: höchstens 8 Punkte, bei bekannter Dauer mit Zeitplan.
12. Offene Fragen an die Lehrkraft, dazu Quellen & Abdeckung.

## 6. Erklären und Darstellen

- **Jeden neuen Begriff und jeden Rechen- oder Umformungsschritt** beim ersten Auftreten in einem Satz erklären, mit Einheit und Zahlenbeispiel. Zu jeder Regel das Warum; physikalisch und sprachlich genau.
- **Typische Verständnisfragen** vorwegnehmen und beantworten (Bedeutung einer Fläche, Vorzeichen, Unterschied ähnlicher Größen). Spätere Rückfragen des Nutzers kommen in den Zettel.
- **Erklärketten:** Zu jedem Vorgang, den man erklären muss, eine Klausur-Formulierung „Ursache ⇒ … ⇒ Beobachtung“, jeder Pfeil ein begründeter Satz.
- **Darstellung:**
  - Vergleich → Tabelle
  - Ablauf oder Rechenweg → nummerierte Schritte
  - Verse → Blockzitat mit Versnummern, jede Zeile mit `\` am Ende
  - Eselsbrücken nur aus dem Unterricht oder markiert
- **Grafiken:**
  - **Originale zuerst:** Abbildungen aus dem Material und von verlinkten Seiten (Tafelbilder, Tabellen, Schemata, Simulator-Ansichten) als Bild übernehmen. Scharf, auf den Inhalt zugeschnitten (Python/PIL), mit Quellenmarke, an der passenden Stelle. Wichtige Bilder bekommen nummerierte Markierungen ①②③ und eine Legende darunter.
  - **Eigene Zeichnungen** nur, wo es kein Original gibt: Skizzen aus den Notizen neu zeichnen, Graphen, Flächen, Verfahren, Zeitleiste, Stammbaum. Nie Original und Nachzeichnung desselben Inhalts.
  - Achsen mit Größe und Einheit beschriftet, Werte an den Achsen, nichts überlappt, nichts abgeschnitten. Jede Grafik ansehen.
  - So groß wie nötig: `![Titel|60](pfad)` setzt die Breite auf 60 % der Textbreite.
- **Fachschwerpunkte:**
  - Mathe, Naturwissenschaften: Formeln mit Größen und Einheiten, Herleitungen, Rechenschema, Pflicht-Skizzen.
  - Informatik: Programme und Tabellen aus dem Unterricht; lange Programme setzt das Skript zweispaltig.
  - Bio, Erdkunde: Prozesse als Grafik, Material- und Diagrammauswertung.
  - Deutsch, Kunst, Musik: Analyse-Vorgehen, Mittel → Wirkung, Dreischritt Beobachtung → Beleg → Deutung.
  - Fremdsprachen: Vokabeln mit Beispielsatz, Grammatik mit Signalwörtern, Redemittel je Aufgabentyp.
  - Geschichte, Politik: Zeitstrahl, Ursachen–Anlass–Folgen, Quellenanalyse-Schema, Urteilskriterien.
  - Religion, Ethik, Philosophie: Positionen und Argumente.
  - Latein: Formentabellen, Konstruktionen, Übersetzungsschritte.

## 7. Formeln

- **Nur Formeln in LaTeX:** als ```latex-Block mit reinem TeX ohne `$`.
  - `aligned` für Rechnungen und zum Umbrechen langer Formeln
  - Einheiten als `\text{ m}`
  - Dezimalkomma als `{,}`
- Im Fließtext Unicode statt LaTeX: U_ind, x₀, ·, →, Δ.
- Klammern paarig; jedes Symbol beim ersten Auftreten mit Einheit erklärt.
- **Jedes Symbol hat genau eine Bedeutung** (nicht E für Feld und Energie, sonst E_el und W). Abweichungen zur Formelsammlung stehen in der Legende.

## 8. Übungen und Selbsttest

- **Nur Aufgaben, die dran waren:** aus dem Material, Hausaufgaben, alten Arbeiten. Das Buch liefert höchstens die Aufgabenstellung, der Lösungsweg folgt dem Unterricht. Schritt für Schritt: Gegeben/Gesucht → Ansatz → Rechnung bzw. Argumentation → Ergebnis mit Einheit und Antwortsatz → Fehlerfalle.
- **Neue Aufgaben** (3–8): nur vom Typ der Unterrichtsaufgaben, gemischt, leicht bis schwer, Schwerpunkt Schwachstellen. Lösungen zugeklappt: `<details><summary>Lösung 1</summary> … </details>`.
- **Selbsttest:** 8–15 Fragen, mindestens ein Drittel Verständnis und Transfer. Die Frage steht im `<summary>`, die Antwort im Toggle.

## 9. Prüfen vor der Lieferung (Pflicht)

1. **Material Zeile für Zeile prüfen:**
   - Rechnungen mit Python nachrechnen (Einheiten, Zehnerpotenzen, Vorzeichen)
   - Formeln gegen Formelsammlung und Buch
   - Fakten, Namen, Daten
   - Zitate und Vers-/Zeilenangaben gegen den Text; Metrum und Stilmittel selbst bestimmen
   - Sprachfehler
   - mehrdeutige Handschrift (1/7, ν/v)

   Funde kommen in den Fehler-Abschnitt.
2. **Zettel prüfen:** alle prüfbaren Aussagen auflisten und jede gegen ihre Quelle prüfen. Rechnungen auf einem zweiten Weg, Übungen blind neu lösen.
3. **Zweitprüfung** in einem getrennten Durchgang (Subagent, falls vorhanden): „Finde jeden fachlichen Fehler im Zettel, jeden nicht gemeldeten Fehler im Material, jede Aussage ohne Beleg, jedes fehlende Prüfungsthema. Rechne alles nach. Nur Funde mit Fundstelle und Begründung.“ Funde prüfen und beheben; bei mehr als 2 echten Funden noch eine Runde.
4. Unsicheres nie als Tatsache, sondern in die Offenen Fragen.

**Checkliste:**
- [ ] Jede Seite jeder Quelle und jeder verlinkten Seite ausgewertet (Text und Bilder), nichts aus dem Heft fehlt?
- [ ] Stoffgrenze, Ausgabe und Seitenzahlen geprüft, Seitenobergrenze eingehalten?
- [ ] Konventionen, Schemata, Musterlösungen und Reihenfolge wie im Unterricht?
- [ ] Grundlagen, Begriffe und Rechenschritte erklärt, Symbole eindeutig, Erklärketten da?
- [ ] Originalgrafiken eingebaut, keine Dopplungen, Achsen beschriftet, alles angesehen?
- [ ] Nur Aufgaben, die dran waren; alte Arbeiten ausgewertet; Lösungen zugeklappt?
- [ ] Etiketten, Legende und Quellenmarken einheitlich, kein LaTeX im Fließtext?
- [ ] Zweitprüfung erledigt, jede PDF-Seite angesehen?

## 10. Lieferung: Claude Doc und PDF

**A. Doc:**
- Der Docs-Anleitung folgen: Gerüst mit `pending`-Blöcken, Abschnitt für Abschnitt füllen, zum Schluss einfärben (§4).
- Titel `Lernzettel <Fach> – <Thema>` (en `<Subject> – Study Sheet`, fr `Fiche de révision – <thème>`).
- Echte Zeichen schreiben, keine `\u`-Escapes.
- Ohne Docs-Werkzeuge stattdessen die .md-Datei liefern.

**B. PDF** – nicht den Docs-Export nehmen (LaTeX bleibt roh, Lösungen offen):
1. Den Zettel als `<Titel>.md` in den Ausgabeordner schreiben, Inhalt gleich dem Doc. Bilder als `![Titel|Breite](absoluter Pfad)`. Diagramm-Widgets per `read(…, engine="widget", payload={"kind":"screenshot"})` als Bild holen, sonst mit matplotlib oder als SVG zeichnen.
2. Rendern mit `python -X utf8 "<Skill-Ordner>/build_pdf.py" "<Titel>.md" --lang de|en|fr|es [--aids "FS,Buch"] [--narrow]`. Das Skript:
   - setzt die Formeln mit KaTeX und verkleinert zu breite Formeln
   - macht aus Etiketten-Absätzen farbige Kästen und färbt die Marken
   - setzt Codeblöcke ab 30 Zeilen zweispaltig
   - verschiebt die Lösungen ans Ende
   - gibt die Seitenzahl aus

   Es läuft offline mit Edge, Chrome oder Chromium, sonst mit Playwright. Scheitert es, die .md-Datei liefern und den Fehler nennen; nie ein PDF mit rohem LaTeX.
3. **Jede Seite ansehen** (`pdftoppm -png -r 70`): Formeln im Rand, Zeichen, Tabellen, Bilder scharf und nicht abgeschnitten, Lösungen am Ende, Seitenzahl ≤ Grenze. Beheben und neu rendern.
4. Das PDF als Download geben und den Doc-Link nennen.

**Bericht** in 3–5 Sätzen:
- was abgedeckt ist und wie geprüft wurde
- welche Fehler im Material korrigiert wurden
- welche Themen nur aus dem Buch stammen
- was offen ist (Lücken, ungeprüfte Seiten, Fragen an die Lehrkraft)
- was nicht aus dem Material stammt und selbst nachgeprüft werden sollte
