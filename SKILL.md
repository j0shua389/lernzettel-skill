---
name: lernzettel
description: Erstellt einen prüfungsnahen, hochwertigen Lernzettel (Study Sheet, fiche de révision) aus Unterrichtsmaterial – Notizen, Tafelbilder, Buchseiten, Arbeitsblätter, Grafiken, Aufgaben – als Claude Doc plus PDF für GoodNotes/Notability. Verwenden, wenn der Nutzer einen Lernzettel, Spickzettel, eine Zusammenfassung zum Lernen, ein Study Sheet oder eine Vorbereitung auf Kursarbeit/Klausur/Test/Abitur/Prüfung möchte – in jedem Fach, jeder Klassenstufe und jeder Sprache.
---

# Lernzettel

Ziel: ein Lernzettel, der direkt nach dem Erstellen fertig ist – fachlich korrekt, auf **diese** Prüfung bei **dieser** Lehrkraft zugeschnitten, ohne Nachbessern. Leitfrage bei jedem Satz: **Bringt das in der Klausur Punkte?**

Der Skill gilt für jedes Fach, jede Stufe (Unterstufe bis Uni) und jede Sprache. Sprache des Zettels = Unterrichtssprache des Fachs (Englisch-LK und Bili auf Englisch, Französisch auf Französisch, Latein und Physik auf Deutsch). Erklärungen, Etiketten und Überschriften in dieser Sprache; schwierige Fachbegriffe in Fremdsprachenfächern bei Bedarf mit Übersetzung in Klammern.

**Umgebung.** Gedacht für die Claude-App (claude.ai, Desktop, Mobil) mit eingeschalteter Code-Ausführung:
- **Material:** Anhänge im Chat (liegen unter `/mnt/user-data/uploads/`), Projektdateien und verbundene Dienste (Google Drive, Notion …).
- **Skill-Ordner** mit `build_pdf.py` und `vendor/`: meist `/mnt/skills/user/lernzettel/`; sonst `find / -name build_pdf.py -path "*lernzettel*" 2>/dev/null`.
- **Ausgabe:** Dateien nach `/mnt/user-data/outputs/` schreiben und dem Nutzer als Download anbieten.
- Läuft der Skill woanders (z. B. Claude Code), gelten dieselben Schritte mit den dortigen Ordnern und Werkzeugen.

Fehlt ein Werkzeug (keine Claude Docs, kein Diagramm-Widget), gilt der Ersatzweg im jeweiligen Abschnitt; der Rest bleibt gleich.

## 1. Was einen sehr guten Lernzettel ausmacht

1. **Unterrichtstreu:** Er lehrt den Stoff so, wie er im Kurs behandelt wurde – mit den Begriffen, Definitionen, Lösungswegen und Schreibweisen der Lehrkraft.
2. **Vollständig im Umfang, knapp im Text:** Jedes Prüfungsthema ist abgedeckt, aber nichts darüber hinaus (80/20).
3. **Priorisiert:** Man sieht, was sicher drankommt und was Randthema ist.
4. **Verständnis vor Auswendiglernen:** Zu jeder Regel das *Warum* in einem Satz und ein konkretes Beispiel aus dem Unterricht.
5. **Prüfungskompetenz:** Er zeigt, *wie* man Punkte holt – Operatoren, Vorgehen, Formulierungen, typische Fehler.
6. **Aktivierend:** Übungen, Selbsttest und Lösungen getrennt, damit man sich abfragen kann.
7. **Visuell einheitlich:** Ein festes Farb- und Etikettensystem (§4), Tabellen und Grafiken statt Textwänden, genug Weißraum.
8. **Fehlerfrei und überprüfbar:** Alles nachgerechnet, Fehler im Material korrigiert, jede Aussage mit Quelle.
9. **Wiederholbar:** Eine Seite „Auf einen Blick“ für die letzten 10 Minuten vor der Prüfung.

## 2. Vor dem Schreiben: Umfang klären und Notizen finden

### 2.1 Prüfungsrahmen

**Erst das Material lesen, dann schreiben.** Nie einen ersten Entwurf aus allgemeinem Wissen erstellen und später „anpassen“: Seitenzahlen, Personen, Begriffe, Aufgabenformate und Konventionen kommen aus dem Material, sonst stimmen sie nicht.

Aus dem Material ermitteln, sonst einmal gesammelt fragen (nur was fehlt):
- Fach, Stufe, **Themen**, Datum, Dauer, Sprache.
- **Genaue Grenze des Stoffs:** „bis S. 145“, „Kapitel 1–4“, „seit dem 3.11.“. Was dahinter liegt (z. B. ein späteres Kapitel), kommt nicht rein, auch nicht als Ausblick.
- **Aufgabentypen und Teile der Prüfung** (Rechnen, Verständnis, Analyse, Monolog, Commentaire, Erörterung, Übersetzung, Vokabeln …) und ihre Gewichtung.
- **Erlaubte Hilfsmittel** und was darin erlaubt ist (Buch mit Markierungen und Überschriften? Formelsammlung? Wörterbuch? Taschenrechner?).
- **Ausgabe** von Lektüre und Buch (Verlag, Auflage, z. B. Reclam): Seiten- und Zeilenangaben müssen zur Ausgabe des Schülers passen, sonst sind sie wertlos.
- **Gewünschte Länge**, falls der Nutzer eine Seitenzahl nennt; sie gilt dann vor §5.

### 2.2 Themen festlegen

- **Eine Themenliste der Lehrkraft** (Tafel, Arbeitsblatt, Mail, Checkliste, Erwartungshorizont) ist das Gerüst: jeder Punkt wird abgedeckt, die Gliederung folgt ihr.
- **Vom Nutzer genannte Themen** („Induktion und Lenz“, „alles seit den Herbstferien“) gelten genauso. Unscharfe Angaben („seit den Herbstferien“, „Kapitel 3“) über Daten, Überschriften und Seitenzahlen in den Notizen in konkrete Themen übersetzen.
- **Keine Themen genannt:** aus den Notizen ableiten (Überschriften, Daten, Hausaufgaben) und die abgeleitete Liste dem Nutzer in einer Zeile zur Bestätigung zeigen, bevor der Zettel entsteht.

### 2.3 Notizen zu jedem Thema suchen

Für jedes Thema aktiv nach Material suchen, nicht nur im Angehängten:
- **Angehängtes zuerst vollständig lesen:** jede Seite, jedes Foto, jede PDF-Seite, auch eingescannte und handschriftliche Seiten, Randnotizen und rote Korrekturen. Bilder ansehen, nicht nur Dateinamen. Handschrift sorgfältig entziffern; Unleserliches als offene Frage notieren, nicht raten.
- **Seitenliste abhaken:** Für jede Quelle (Heft, jedes Arbeitsblatt, jede angegebene Buchseite) festhalten, welche Seiten es gibt und dass jede ausgewertet ist. Am Ende darf keine Seite fehlen, und jeder Versuch, jede Herleitung, jedes Diagramm und jede Skizze aus dem Heft muss im Zettel wiederzufinden sein.
- **Weitere Quellen des Nutzers durchsuchen,** wenn er sie nennt oder die Verbindungen dafür da sind: Chat-Anhänge, Projektdateien, Google Drive, Notion, Claude Docs, frühere Lernzettel desselben Fachs (dort auch Stil und Lehrerhinweise).
- **Suchbegriffe breit wählen:** Themenwort, Synonyme, Fachbegriffe, Formelzeichen, die Begriffe in der Unterrichtssprache *und* auf Deutsch/Englisch (Bili!), Namen (Autoren, Personen), Daten der Stunden, Buchseiten.
- **Abdeckungstabelle** im Kopf (bei mehr als 4 Themen auch im Zettel, Abschnitt „Quellen & Abdeckung“ am Ende):

| Thema | Notizen | Arbeitsblätter | Buch | Lehrerhinweis | Umfang | Status |
| --- | --- | --- | --- | --- | --- | --- |
| Lenz'sche Regel | S. 14–15, 12.11. | AB 4 | S. 260 | „kommt sicher dran“ | mittel, ★★★ | gut abgedeckt |
| Selbstinduktion | – | – | S. 262 | – | klein | **nur Buch** |

- **Lücken melden, nicht still füllen:** Gibt es zu einem Thema keine Notizen, vor dem Schreiben kurz Bescheid geben und um Fotos/Mitschriften bitten. Kommt nichts, wird das Thema aus dem Buch erstellt und **gelb als „Nur im Buch“** markiert (§3), nie aus dem Netz.
- **Notizen außerhalb der Themenliste** kommen nicht in den Kern; sie werden im Abschluss-Bericht erwähnt („In deinen Notizen steht noch X, laut Themenliste nicht prüfungsrelevant – soll es rein?“).

### 2.4 Alte Kursarbeiten und Tests auswerten

Korrigierte Arbeiten, Tests, korrigierte Hausaufgaben und Aufsätze (z. B. eine Charakterisierung mit roten Anmerkungen) und Erwartungshorizonte sind das beste Material für die Lehrkraft-Vorlieben und die eigenen Schwachstellen. Liegen welche vor (oder gibt es sie in den durchsuchten Ordnern), werden sie vollständig gelesen, auch die Randbemerkungen, Punkte je Aufgabe und der Kommentar unter der Arbeit. Sonst einmal fragen, ob es welche gibt.

**Lehrkraft-Vorlieben** (was gibt Punkte, was kostet sie):
- Aufgabenformat und Operatoren, die sie benutzt; wie viele Punkte welcher Teil bringt (Erwartungshorizont).
- Was sie ausdrücklich verlangt: Antwortsatz, Einheiten, Begründung, Skizze, Zitierweise, Gliederung, Einleitungssatz, Fachsprache.
- Wiederkehrende Randbemerkungen („Beleg?“, „Einheit!“, „zu ungenau“, „Fachbegriff“, „Bezug zur Aufgabe“).
- Notation und Lösungswege, die sie in Musterlösungen verwendet.

**Schwachstellen des Schülers** – eine Tabelle, nicht nur eine Aufzählung:

| Fehler | Wo (Arbeit, Aufgabe) | Häufigkeit | Ursache | Gegenmittel im Zettel |
| --- | --- | --- | --- | --- |
| Einheit cm² nicht in m² umgerechnet | KA 1, A2b; Test 3, A1 | 2× | Umrechnung vergessen | Fehlerfalle bei der Formel + Übung 3 |
| These ohne Textbeleg | KA 2, A1 | 3 Randbemerkungen | Dreischritt fehlt | Klausur-Formulierung + Selbsttest 5 |

- Fehler nach Ursache ordnen: **Wissen** (Begriff falsch), **Verständnis** (Zusammenhang falsch), **Methode** (Vorgehen, Aufbau), **Form** (Einheiten, Zitate, Antwortsatz, Rechtschreibung), **Zeit** (Aufgaben nicht fertig).
- Was wiederholt auftaucht, zählt mehr als ein einzelner Ausrutscher. Was schon in einer späteren Arbeit richtig war, gilt als behoben.
- Fehler mit Punktabzug zählen mehr als Randbemerkungen ohne Abzug.

**So kommt das in den Zettel:**
- Jede Schwachstelle wird an der Stelle, wo sie passiert, zur **Fehlerfalle** mit Quellenmarke `[KA 1, A2b]`; Lehrkraft-Vorlieben werden zu **Lehrerhinweisen** und in „Was die Lehrkraft sehen will“ gesammelt.
- Ein kurzer Abschnitt **„Deine Schwachstellen aus den letzten Arbeiten“** (§5, Punkt 4): die 3–5 wichtigsten Muster mit Gegenmittel, sachlich und ermutigend formuliert („passiert dir oft: …; so vermeidest du es: …“), nie die Note oder Punktzahl.
- Themen und Aufgabentypen mit Schwachstellen bekommen **mehr Platz und mehr Übungen** (§5 Länge, §9), Aufgaben aus alten Arbeiten werden mit korrekter Lösung nachgerechnet.
- Die Prüfungstag-Checkliste nennt die 2–3 häufigsten eigenen Fehler als letzten Kontrollschritt („Einheiten umgerechnet? Jede These belegt?“).
- Was die Lehrkraft in einer alten Arbeit als falsch angestrichen hat, obwohl es richtig ist (oder umgekehrt), kommt in „Offene Fragen an die Lehrkraft“, nicht stillschweigend in den Zettel.
- Alte Arbeiten aus einem **anderen Thema** zählen trotzdem für Vorlieben und Methoden-/Formfehler, nicht für Inhalte.

## 3. Quellen: Notizen sind das Lernmaterial

**Rangfolge (höher schlägt niedriger):**
1. **Lehrkraft:** Lehrerhinweise, Tafelbilder, Lehrerlösungen, Korrekturen in alten Arbeiten, Erwartungshorizonte.
2. **Eigene Notizen** und Arbeitsblätter aus dem Unterricht.

**Unterrichtsfassung übernehmen, nicht neu erfinden:**
- **Konventionen und Bezeichnungen** genau wie im Unterricht: Stromrichtung (physikalisch/technisch) und die Hand dazu, Vorzeichen, Formelzeichen, Koordinaten, Gliederungsschemata. Ist unklar, welche gilt, vor dem Schreiben fragen.
- **Schemata, Tabellen und Begriffe aus dem Unterricht** (z. B. Mittel der indirekten Charakterisierung, eine Aspekte-Tabelle, ein Analyse-Schema) unverändert als Gerüst nehmen; allgemeines Wissen ergänzt höchstens.
- **Musterlösungen und Formulierungen der Lehrkraft** übernehmen: Aufbau, Lösungsweg, Antwortsatz, Fachausdrücke, typische Satzanfänge. Sie sind die Vorlage für Übungslösungen und Klausur-Formulierungen.
- **Aufbau wie im Heft:** Reihenfolge der Themen und innerhalb eines Themas die Reihenfolge des Unterrichts (z. B. Versuch → Beobachtung → Erklärung → Formel → Anwendung).
3. **Buch und Formelsammlung** – nur so weit, wie sie im Unterricht vorkamen.
4. **Eigenes Wissen/Web** – nur zur Erklärung oder als markiertes Zusatzwissen.

**Umgang mit dem Buch:**
- Das Buch **erklärt und belegt**, es **bestimmt nicht den Inhalt**. Definitionen, Herleitungen, Lösungswege und Begriffe kommen aus dem Unterricht; das Buch liefert Seitenverweise, Formulierungshilfe und Zitate.
- **Buchseiten, die als Hausaufgabe oder Lektüre aufgegeben waren,** zählen als Unterrichtsstoff.
- **Was nur im Buch steht** (andere Herleitung, zusätzliche Fälle, Exkurse, Kästen, Begriffe, die im Kurs nicht fielen), wird weggelassen – oder, wenn es zu einem Prüfungsthema gehört, knapp aufgenommen und als **Nur im Buch** markiert, mit dem Hinweis „im Unterricht so nicht besprochen – klären, ob prüfungsrelevant“.
- **Widerspricht das Buch dem Unterricht** (andere Definition, Schreibweise, Vorzeichenkonvention, Methode), gilt die Unterrichtsfassung; der Unterschied steht als **Fehlerfalle** daneben („Das Buch rechnet mit technischer Stromrichtung, im Unterricht physikalische – in der Klausur die aus dem Unterricht“).
- Nie Buchtext abschreiben: in eigenen, knappen Worten, im Wortlaut des Kurses.

**Synthese und Prüfung:**
- Dasselbe aus Notizen, Blatt und Buch einmal schreiben, nicht dreimal. Schreibweisen vereinheitlichen und den Unterschied einmal nennen.
- **Alles nachprüfen:** jede Rechnung nachrechnen, jede Vers-/Zeilen-/Seitenangabe und jedes Zitat gegen den Text prüfen, Daten und Namen gegen das Buch. Fehler und Widersprüche kommen in den Abschnitt **„Fehler und Widersprüche in deinem Material“** (Fundstelle → was dort steht → was richtig ist → warum). Bei Fehlern der Lehrkraft (Arbeitsblatt, Tafel) höflich als „vermutlich Tippfehler, kurz nachfragen“ formulieren.
- **Nichts erfinden:** keine ausgedachten Zitate, Seitenzahlen, Daten, Werte. Unsicheres kommt in „Offene Fragen“.
- **Seitenzahlen nie schätzen:** nur aus der Ausgabe des Nutzers (§2.1), nachgesehen im Material. Lässt sich eine Seite nicht prüfen, steht sie mit „(Seite ungeprüft)“ da und in „Offene Fragen“; nie ein stilles „~S. 41“.
- **Inhalte von außen mit einer zuverlässigen Quelle prüfen:** Was nicht im Material steht, aber gebraucht wird (Handlung einer Lektüre, Lebensdaten, Ablauf eines Ereignisses), gegen eine zuverlässige Quelle abgleichen (Lektürehilfe des Verlags, Prüfungsamt wie AQA, Fachlexikon, Reclam-Nachwort) und mit `[Web: …]`/`[allgemein]` als Zusatzwissen markieren. Im Abschluss-Bericht sagen, was der Nutzer selbst nachprüfen sollte.
- **Quellenmarken** an jeder Formel, Definition, jedem Zitat, Faktum und jeder Aufgabe, immer im selben Format in eckigen Klammern, am Satz- oder Zeilenende:

| Quelle | Marke |
| --- | --- |
| Notizen | `[Notizen 12.11.]` oder `[Notizen S. 14]` |
| Tafelbild, Lehrerlösung | `[Tafel 12.11.]`, `[Lehrerlösung]` |
| Korrigierte alte Arbeit, Test | `[KA 1, A2b]`, `[Test 3]` |
| Arbeitsblatt | `[AB 3]` |
| Buch | `[Buch S. 204]` (bei mehreren Büchern Kurztitel: `[Metzler S. 204]`) |
| Erlaubtes Hilfsmittel | sein Kürzel + Fundstelle: `[FS S. 30]`, `[Wörterbuch]`, `[Atlas S. 88]`, `[GG Art. 20]` |
| Primärtext | `V. 12`, `Z. 5–7`, `l. 14`, `p. 10` |
| Außerhalb des Materials | `[Web: bpb.de]`, `[allgemein]` – nur an Zusatzwissen |

  Die benutzten Kürzel stehen in der Legende („FS = Formelsammlung, in der Klausur erlaubt“).

### 3.1 Erlaubte Hilfsmittel in der Prüfung

Formelsammlung, Buch, Wörterbuch, Atlas, Periodensystem, Gesetzestext, Taschenrechner/GTR/CAS, Werkausgabe: Was in der Prüfung auf dem Tisch liegt, ändert, was der Zettel leisten muss.
- **Klären, was erlaubt ist** (§2.1), und ob man im Hilfsmittel markieren oder etwas hineinschreiben darf.
- **Liegt das Hilfsmittel als Datei/Foto vor, ganz lesen.** Es ist die Referenz für Schreibweisen und Formeln: Formeln in den Notizen dagegen prüfen, Unterschiede (Zeichen, Einheiten, Konventionen) als **Fehlerfalle** nennen.
- **Was im Hilfsmittel steht, muss man finden und anwenden, nicht auswendig können:** Im Zettel steht dann nicht die ganze Herleitung, sondern die Fundstelle (Hilfsmittel-Marke, Farbe nach §4), was die Zeichen dort bedeuten und wann man die Formel nimmt. Was **nicht** im Hilfsmittel steht (Herleitungen, Bedingungen, Vorzeichenregeln, Interpretation), bekommt **Merke**.
- **Hilfsmittel-Wegweiser:** eine Tabelle Thema → Fundstelle im Hilfsmittel → was man daraus braucht → Stolperstein (z. B. „FS S. 40 → ε₀, e, mₑ → FS rundet anders als das Buch“). Ist das Buch erlaubt, wird der Wegweiser zum Register fürs Buch.
- **Darf man ins Hilfsmittel schreiben/markieren,** eine **Eintragsliste**: Seite → Überschrift oder Stichwort zum Eintragen → was man dort markiert (z. B. „S. 34: ‚Verhaftung Roberts‘ – Zitat Z. 12–15 markieren“). So wird das Buch in der Prüfung selbst zum Lernzettel.
- **Wörterbuch:** Nachschlagestrategie (nur Schlüsselwörter, Genus/Konstruktion prüfen, nicht jede Vokabel), typische Fallen beim Nachschlagen.
- **Taschenrechner/GTR/CAS:** die Tastenfolgen bzw. Menüwege, die im Unterricht gezeigt wurden, als nummerierte Schritte, und was trotzdem auf dem Papier stehen muss (Ansatz, Zwischenergebnisse).

## 4. Einheitliches Farb- und Etikettensystem

Jede Markierung = **fettes Etikett am Absatzanfang + feste Farbe**. Die Farbe trägt nie allein die Bedeutung (Schwarz-Weiß-Druck, Farbschwäche), das Etikett schon. Immer dieselben sechs Kategorien, in jedem Fach, keine eigenen Erfindungen:

| Kategorie | Wofür | Farbe | de | en | fr | es |
| --- | --- | --- | --- | --- | --- | --- |
| Kernwissen | Definition, Regel, Merksatz, der sitzen muss | blau | Merke: | Remember: | À retenir : | Recuerda: |
| Lehrerhinweis | was die Lehrkraft betont, angekündigt oder korrigiert hat | lila | Lehrerhinweis: | Teacher's note: | Remarque du prof : | Nota del profesor: |
| Klausur-Formulierung | Satzbausteine, Vorgehen, Erklärketten | grün | Klausur-Formulierung: | Exam phrase: | Formulation : | Expresión útil: |
| Fehlerfalle | Verwechslungen, Rechenfallen, Punktabzüge | rot | Fehlerfalle: | Trap: | Piège : | Trampa: |
| Nur im Buch | im Buch, im Unterricht nicht so besprochen | gelb | Nur im Buch: | Book only: | Seulement dans le manuel : | Solo en el libro: |
| Zusatzwissen | Fakten über das Material hinaus | grau | Zusatzwissen: | Extra knowledge: | Pour aller plus loin : | Información extra: |

- **Einzelne Wörter** in Listen oder Tabellen statt eines ganzen Absatzes: Kurzmarke in Klammern dahinter, `(nur Buch)` / `(Zusatz)` (en: `(book only)` / `(extra)`; fr: `(manuel)` / `(en plus)`; es: `(solo libro)` / `(extra)`).
- **Allgemeines Fach- und Methodenwissen** (wie man ein Metrum bestimmt, Ableitungsregeln) ist kein Zusatzwissen und bleibt unmarkiert; markiert werden inhaltliche Fakten von außen.
- **Zusatzwissen sparsam:** nur, wenn es das Verständnis eines Prüfungsthemas trägt, in 1–2 Sätzen. Was keinen Bezug zum Unterricht hat (weiterführende Integrale, Differentialgleichungen aus der Formelsammlung, die nicht dran waren, große Vergleichstabellen), fliegt raus.
- **Legende** gleich nach dem Lead: nur die tatsächlich benutzten Kategorien, jede mit Etikett und Ein-Satz-Erklärung.
- **Quellenmarken** (§3) sind klein und unauffällig; nur Marken eines **in der Prüfung erlaubten Hilfsmittels** sind **türkis**, damit man auf einen Blick sieht: „das finde ich in der Klausur nachgeschlagen“.
- **Weitere Hervorhebung:** Fettdruck nur für Fachbegriffe (möglichst die im Kurs/Buch fetten), kein Unterstreichen, keine weiteren Farben.
- **Priorität** bei Themen, wo die Gewichtung bekannt ist: hinter der Überschrift `★★★` (sicher dran/angekündigt), `★★` (wichtig), `★` (Rand), erklärt in der Legende.

**Farben im Doc:** Nachdem alle Abschnitte gefüllt sind, in **einem** `update` die Etiketten einfärben, je Kategorie ein `format`-Op, nur für tatsächlich benutzte Etiketten (ein Etikett ohne Treffer lässt den ganzen Aufruf scheitern):
`{"op":"format","target":{"kind":"find","text":"Merke:","allowMultiple":true},"add":[{"type":"highlight","color":"blue"}]}` – Lehrerhinweis `purple`, Klausur-Formulierung `green`, Fehlerfalle `pink`, Nur im Buch `yellow`, Zusatzwissen `grey`; Kurzmarken wie `(nur Buch)` genauso. Hilfsmittel-Marken: je verschiedener Marke ein Op `{"op":"format","target":{"kind":"find","text":"[FS S. 40]","allowMultiple":true},"add":[{"type":"textColor","color":"teal"}]}`.
**Farben im PDF:** macht `build_pdf.py` automatisch (farbige Kästen und Kurzmarken in denselben Farben).

## 5. Aufbau

**Zwei Teile, klar getrennt:** Kern-Lernzettel (Theorie, Methoden, Merksätze) und Übungsteil (bei viel Material im eigenen Tab „Übungen“).

**Länge richtet sich nach dem Stoff, nicht nach einer festen Seitenzahl.** Vor dem Schreiben pro Thema den Umfang schätzen (Spalte „Umfang“ in §2.3) und den Platz danach verteilen; Themen mit Schwachstellen aus alten Arbeiten (§2.4) eine Stufe höher einordnen:

| Umfang eines Themas | Kern | Übung/Selbsttest |
| --- | --- | --- |
| klein (1 Stunde, 1–2 Begriffe/Regeln) | ¼–½ Seite | 1–2 Aufgaben/Fragen |
| mittel (Doppelstunde bis Woche, mehrere Regeln, 1 Verfahren) | ½–1 Seite | 2–4 |
| groß (mehrere Wochen, Verfahren + Anwendungen, eigene Aufgabentypen) | 1–2 Seiten | 4–8 |

- Zusätzlich nach Prüfungsrelevanz gewichten: angekündigte Schwerpunkte (★★★) bekommen mehr Platz, Randthemen (★) weniger.
- Feste Teile (Lead, Legende, Auf einen Blick, Lehrkraft-Hinweise, Wegweiser, Checkliste) zusammen etwa 1–1,5 Seiten.
- Daraus ergibt sich die Gesamtlänge: ein Test über 2 kleine Themen hat vielleicht 2 Seiten Kern, eine Abiturklausur über 10 große Themen 15. Beides ist richtig.
- **Grenzen in beide Richtungen:** kein Thema länger, als sein Stoff hergibt (kein Skript, keine nacherzählten Buchabschnitte), keins so kurz, dass ein Prüfungsaufgabentyp fehlt; keine gequetschte Textwand, genug Weißraum.
- Am Ende vergleichen: weicht ein Thema deutlich von seiner Schätzung ab, kürzen oder ergänzen.

**Feste Gliederung:**
1. Titel + Byline, dann **ein Lead-Satz**: was drankommt, wann, mit welchen Hilfsmitteln, womit abgeglichen.
2. **Legende** (§4).
3. **Auf einen Blick:** die ganze Prüfung auf einer halben Seite – Übersichtsgrafik (wie hängen die Themen zusammen) oder 5–10 Kernsätze. Zum Wiederholen kurz vor der Prüfung.
4. **Was die Lehrkraft sehen will:** Bewertungskriterien, Lehrerhinweise, Vorlieben und typische Punktabzüge aus alten Arbeiten (§2.4), darunter **Deine Schwachstellen aus den letzten Arbeiten** (3–5 Muster mit Gegenmittel, falls Arbeiten vorliegen), relevante **Operatoren** mit dem, was sie verlangen (nennen = aufzählen ohne Erklärung; erklären = Ursache und Folge; beurteilen = Kriterien, Abwägung, eigenes Urteil …), in der Prüfungssprache.
5. **Hilfsmittel-Wegweiser** (§3.1), wenn in der Prüfung Hilfsmittel erlaubt sind.
6. **Themenblöcke** in der Reihenfolge der Themenliste bzw. des Unterrichts, max. 3 Überschriftenebenen. Jeder Block: 1–2 Sätze Kernaussage → Details → Beispiel aus dem Unterricht → Fehlerfallen an Ort und Stelle. Hat die Prüfung feste Teile (z. B. Verständnis / Analyse / Commentaire oder Résumé), die Inhalte **nach diesen Teilen** ordnen: je Teil, was man wissen muss, das Vorgehen und fertige Formulierungen. Tabellen statt Fließtext, nichts doppelt.
   - **Grundlagen, die vorausgesetzt werden** (LGS lösen, Graphen von Funktionen verschiedenen Grades, Ableitungsregeln, Einheiten umrechnen, Zeitformen), kurz am Anfang des Blocks erklären, in dem sie gebraucht werden, mit einem Beispiel. Nicht davon ausgehen, dass sie sitzen.
7. **Fachbegriffe/Vokabeln** (wenn viele): Tabelle Begriff → Kurs-Definition → Beispiel; in Fremdsprachen Wort → Übersetzung → Beispielsatz → Stolperstein (Genus, unregelmäßige Formen, falsche Freunde).
8. **Fehler und Widersprüche in deinem Material.**
9. **Übungsteil:** Aufgaben aus dem Unterricht Schritt für Schritt, dann neue Aufgaben (Lösungen zugeklappt).
10. **Selbsttest** (Fragen offen, Antworten zugeklappt).
11. **Checkliste für den Prüfungstag** (`- [ ]`, max. 8 Punkte; bei bekannter Dauer mit Zeitplan, z. B. „10 min Gliederung, 60 min Analyse, 10 min Korrektur“).
12. **Offene Fragen an die Lehrkraft** und bei vielen Themen **Quellen & Abdeckung** (Tabelle aus §2.3).

## 6. Formen: Struktur zeigen statt beschreiben

- **Gegenüberstellung** (Epochen, Begriffe, Zeitformen, Feldtypen) → Vergleichstabelle, Zeile pro Merkmal.
- **Text → Fachbegriff/Bedingung** (Stilmittel → Wirkung, Steckbrief → Gleichung) → zweispaltige Tabelle.
- **Prozess, Rechenweg, Analyseschritte** → nummerierte Liste.
- **Zusammenhänge mit Form** (Ursache–Wirkung, Kreislauf, Zeitstrahl, Figurenkonstellation, Stammbaum, Mindmap, Versuchsaufbau) → Grafik neu zeichnen (Doc: Widget-Diagramm, `guide(topic.diagram)`), Titel = Kernaussage, darunter 1–2 Sätze. Nie einen unscharfen Scan einfügen.
- **Skizzen aus den Notizen** (Stammbaum, Zeitleiste, Versuchsaufbau, Figurenkonstellation, Tafelbild) immer als saubere Grafik übernehmen, nie als Text nacherzählen.
- **Mathe und Naturwissenschaften:** zu Graphen, Flächen (Integral, Fläche zwischen Kurven), Verfahren (Newton, Tangente, Ebenen, Vektoren) und Versuchen eine Abbildung.
- **Jede Grafik:** Achsen mit Größe und Einheit beschriftet, Werte an den Achsen, Beschriftungen ohne Überlappung, Winkel und Pfeile eindeutig. Vor der Abgabe ansehen.
- **Erklärketten:** Zu jedem Vorgang, den man in der Prüfung erklären muss (Versuch, Prozess, Ursache–Folge), eine Kette als **Klausur-Formulierung**: „Ursache ⇒ … ⇒ … ⇒ Beobachtung“, jeder Pfeil ein Satz mit Begründung.
- **Pflicht-Skizzen:** Was man in der Prüfung selbst zeichnen können muss (Feldlinienbild, Schaltplan, Klimadiagramm, Versuchsaufbau, Zeitleiste), kommt als Grafik in den Zettel. Jede Grafik danach per Screenshot-Read prüfen: nichts abgeschnitten, keine Linie durch Text.
- **Grafik aus dem Material, die nicht neu gezeichnet wird** → Verweis + 2–3 Sätze „Was zeigt sie, was muss man ablesen können?“.
- **Gedichte, Liedtexte, Verse** → Blockzitat mit Versnummern, jede Zeile mit `\` am Ende.
- **Eselsbrücken** nur, wenn sie aus dem Unterricht stammen oder wirklich helfen; eigene als Zusatzwissen.

## 7. Fachtypen (Schwerpunkte)

| Fachtyp | Muss rein |
| --- | --- |
| Mathe, Physik, Chemie, Informatik | Formeln mit Größen + Einheiten, Herleitungen aus dem Unterricht, Rechenweg-Schema, Einheitenumrechnung, Pflicht-Skizzen, Musteraufgaben nachgerechnet |
| Biologie, Erdkunde | Fachbegriffe, Prozesse als Ablauf/Kreislauf-Grafik, Diagramm- und Materialauswertung, Fallbeispiele mit Zahlen |
| Deutsch, Literatur, Kunst, Musik | Epochen-/Gattungsmerkmale, Analyse-Vorgehen, Fachbegriffe → Wirkung, Musteranalyse im Dreischritt Beobachtung → Beleg → Deutung, Formulierungen |
| Fremdsprachen | Vokabeln mit Beispielsatz, Grammatikregeln mit Signalwörtern und Ausnahmen, Redemittel nach Aufgabentyp, Textsorten-Aufbau, typische Fehler deutscher Lernender |
| Geschichte, Politik, Wirtschaft | Zeitstrahl, Ursachen–Anlass–Folgen, Akteure und Positionen, Quellen-/Materialanalyse-Schema, Fachbegriffe, Urteilskriterien |
| Religion, Ethik, Philosophie | Positionen und Vertreter, Argumente pro/contra, Begriffe, Erörterungsaufbau, Bezug zu Fallbeispielen |
| Latein, Altgriechisch | Formenlehre-Tabellen, Satzbau-Analyse (Konstruktionen erkennen), Übersetzungsschritte, Lernwortschatz, Stilmittel |

## 8. Formeln und LaTeX

- **Abgesetzte Formeln** → ```latex-Codeblock mit reinem TeX, ohne `$`. Mehrschrittige Rechnungen in `\begin{aligned} … \end{aligned}`, Einheiten mit `\text{ m}`, Dezimalkomma als `{,}` (z. B. `1{,}54`) in Sprachen mit Dezimalkomma.
- **Im Fließtext kein LaTeX:** Unicode statt Markup (U_ind, B², x₀, ·, →, ≈, Δ, μ, √). Normale Zahlen, Daten und einfache Einheiten nie in LaTeX.
- **Nur die Formeln in LaTeX,** alles andere ist normaler Text, normale Tabellen und Listen.
- **Jede Formel prüfen:** Klammern paarig, nichts verschluckt, jedes Symbol beim ersten Auftreten erklärt (Größe, Einheit).
- **Jedes Symbol hat genau eine Bedeutung** im ganzen Zettel (nicht E für Feldstärke und Energie, nicht N für Windungszahl und Teilchenzahl): bei Doppelbelegung Indizes oder andere Zeichen (E_el, W). Abweichungen zur Formelsammlung stehen in der Legende.
- **Jeden Schritt erklären:** Jeder neue Fachbegriff (Flächennormale, Driftgeschwindigkeit …) und jeder Rechen- oder Umformungsschritt (Ableiten nach der Zeit, Kürzen, Einsetzen) wird beim ersten Auftreten in einem Satz erklärt, mit Einheit und einem Zahlenbeispiel. Physikalisch und sprachlich genau formulieren; Bilder wie „ein Streifen der Länge v“ vermeiden, wenn sie schief sind.
- **Formelsammlung kennzeichnen:** Formeln, die genau so in der Formelsammlung stehen, mit Hilfsmittel-Marke und Seite (`[FS S. 30]`); alle anderen als „herleiten“ oder „auswendig“ markieren, herzuleitende mit Herleitung in 2–4 Zeilen.

## 9. Übungsteil und Selbsttest

- **Aufgaben aus dem Material** Schritt für Schritt: Gegeben/Gesucht → Ansatz → Rechnung bzw. Argumentation → Ergebnis mit Einheit/Antwortsatz → Fehlerfalle. Alles selbst nachgerechnet.
- **Aufgaben aus alten Arbeiten** (§2.4) mit korrekter Lösung; dort, wo Punkte verloren gingen, die Fehlerfalle dazu.
- **Nur Aufgaben, die dran waren:** Aufgaben aus dem Material, das als prüfungsrelevant gilt. Buchaufgaben nur, wenn sie im Unterricht oder als Hausaufgabe dran waren; das Buch liefert dann die Aufgabenstellung, die Lösung folgt dem Unterrichtsweg.
- **Typische Verständnisfragen vorwegnehmen** (Was bedeutet die Fläche unter dem Graphen? Warum das Minuszeichen? Was ist der Unterschied zwischen B und Φ?) und im Themenblock beantworten. Stellt der Nutzer später Rückfragen, kommen die Antworten in den Zettel.
- **Neue Übungsaufgaben** (3–8), nur vom Typ der Aufgaben aus dem Unterricht und als eigene gekennzeichnet: decken alle Aufgabentypen der Prüfung ab, Schwerpunkt auf den eigenen Schwachstellen, gemischt statt themenweise sortiert, von leicht (Wiedergeben) bis schwer (Anwenden, Beurteilen). Lösungen zugeklappt: `<details><summary>Lösung 1</summary> … </details>`.
- **Selbsttest:** 8–15 Fragen zum Abdecken, keine reinen Ja/Nein-Fragen, mindestens ein Drittel Verständnis- und Transferfragen. Antworten zugeklappt, die Frage steht in `<summary>`.
- Material von außen (fremder Übungstext) als Zusatzwissen kennzeichnen.

## 10. Lieferung: immer Claude Doc **und** PDF

**A. Claude Doc**
- Docs-Anleitung befolgen: Doc zuerst mit Gliederung (ein `pending`-Block pro Abschnitt) anlegen, öffnen, dann Abschnitt für Abschnitt füllen, zum Schluss die Etiketten einfärben (§4).
- Titel: `Lernzettel <Fach> – <Thema>` in der Zettel-Sprache (en `<Subject> – Study Sheet`, fr `Fiche de révision – <thème>`).
- Echte Zeichen schreiben (ä, Ü, ², →), keine `\u`-Escapes: dabei entstehen leicht falsche Buchstaben (Ú statt Ü).
- **Keine Claude-Docs-Werkzeuge verfügbar?** Dann statt des Docs die Markdown-Datei aus B.1 mitliefern (lässt sich in Notion, Obsidian, Google Docs einfügen) und das sagen.

**B. PDF** – *nicht* den PDF-Export der Docs nehmen (LaTeX erscheint als roher Code, Lösungen stehen offen unter den Fragen). Stattdessen:
1. Den fertigen Zettel als Markdown-Datei schreiben, Inhalt identisch zum Doc, als `<Titel>.md` in den Ausgabeordner (Tabelle „Umgebung“ oben, oder den Ordner, den der Nutzer nennt). Byline als Klartext, Toggles als `<details><summary>…</summary>` mit Leerzeilen, LaTeX als ```latex-Blöcke, Etiketten wie in §4.
2. Diagramme: pro Docs-Widget `read(…, engine="widget", payload={"kind":"screenshot"})`; das PNG landet als Datei. Ohne Widget das Diagramm als SVG-Datei schreiben oder mit Python (matplotlib) als PNG zeichnen. In der Markdown-Datei mit `![Kernaussage](<absoluter Bildpfad>)` an der Stelle des Diagramms einbinden.
3. Rendern: `python -X utf8 "<Skill-Ordner>/build_pdf.py" "<Titel>.md" --lang de|en|fr|es --aids "FS,Buch"`. `--aids` = Kürzel der erlaubten Hilfsmittel (weglassen, wenn keine). Das Skript setzt die Formeln (KaTeX), färbt Etiketten-Absätze, Kurzmarken und Hilfsmittel-Marken nach §4, setzt Quellenmarken klein und grau, lässt rechts Rand für Notizen und verschiebt alle Lösungen in einen Lösungsteil am Ende. Läuft offline (KaTeX und marked liegen im Ordner `vendor/`). Druckt mit Edge, Chrome oder Chromium; ist keiner installiert, mit Playwright (`pip install playwright && playwright install chromium`). Scheitert beides, dem Nutzer die .md-Datei geben und den Fehler nennen; nie ein PDF mit rohem LaTeX ausliefern.
4. **Jede PDF-Seite ansehen** (als Bild; in der App z. B. mit `pdftoppm -png -r 80` umwandeln). Prüfen: keine Formel über den Rand (lange Formeln umbrechen: `aligned` mit Zeilenumbruch), alle Zeichen dargestellt (keine Kästchen statt ², ⇒, ε), Tabellen vollständig und lesbar, Grafiken scharf und nicht abgeschnitten, Lösungen am Ende. Fehler im Markdown beheben, neu rendern, erneut ansehen.
5. PDF dem Nutzer geben (Tabelle „Umgebung“) und den Doc-Link nennen.

## 11. Prüfung vor der Lieferung (Pflicht, nie überspringen)

Ein Lernzettel mit Fehlern ist schlimmer als keiner: Man lernt den Fehler. Deshalb wird **zweimal geprüft** – das Material und der fertige Zettel – und erst geliefert, wenn beide Prüfungen sauber sind.

### 11.1 Das Material prüfen (Fehler in den Notizen aufdecken)

Nicht nur die Stellen prüfen, die in den Zettel kommen, sondern das **gesamte prüfungsrelevante Material Zeile für Zeile**:
- **Rechnungen:** jede Rechnung in Notizen, Tafelbildern und Lehrerlösungen mit Python nachrechnen (Code-Ausführung), nicht im Kopf. Einheiten mitprüfen (Einheitenprobe), Zehnerpotenzen, Vorzeichen, Rundung.
- **Formeln:** gegen Buch/Formelsammlung abgleichen; Dimension prüfen (passt die Einheit?).
- **Fakten:** Daten, Namen, Zuordnungen (wer erfand/schrieb/sagte was), Definitionen gegen Buch und andere Notizen.
- **Textarbeit:** Zitate Wort für Wort und Vers-/Zeilenangaben gegen den Primärtext; Metrum, Reim, Stilmittel selbst neu bestimmen statt übernehmen.
- **Sprachen:** Vokabeln, Genus, Formen, Grammatikregeln und Beispielsätze in den Notizen auf Fehler prüfen.
- **Abschreib- und Lesefehler:** Stellen, an denen Handschrift mehrdeutig ist (1/7, ν/v, 10⁻⁶/10⁻⁸), gegen den Zusammenhang prüfen; nicht Entscheidbares als offene Frage.
- **Widersprüche zwischen Quellen** (Notizen vs. Blatt vs. Buch vs. Checkliste) auflisten.

Jeder Fund kommt in „Fehler und Widersprüche in deinem Material“, mit Beleg, warum es falsch ist.

### 11.2 Den fertigen Zettel prüfen

1. **Behauptungsliste:** Alle prüfbaren Aussagen des Zettels herausziehen – jede Zahl, Formel, Rechnung, jedes Datum, jeden Namen, jedes Zitat, jede Seiten-/Versangabe, jede Lösung.
2. **Jede einzelne gegen ihre Quelle prüfen:** Zahl/Rechnung → mit Python neu rechnen, möglichst auf einem zweiten Weg (Probe einsetzen, Einheitenprobe, Größenordnung); Zitat → im Primärtext suchen; Seitenzahl → im Material nachsehen; Faktum → steht es im Material? Wenn nicht: als Zusatzwissen/Nur im Buch markiert, oder streichen.
3. **Übungs- und Selbsttest-Lösungen:** jede Aufgabe neu lösen, ohne auf die eigene Lösung zu schauen, dann vergleichen.
4. **Unabhängige Zweitprüfung** in einem eigenen, getrennten Durchgang: Material und fertigen Zettel neu lesen, als prüfe eine fremde Lehrkraft, die den Zettel nicht geschrieben hat (gibt es ein Werkzeug für Subagenten, damit, sonst selbst). Auftrag: „Finde jeden fachlichen Fehler im Lernzettel, jeden Fehler im Material, den der Zettel nicht meldet, jede Aussage ohne Beleg im Material, jedes fehlende Prüfungsthema. Rechne alles nach. Liste nur Funde mit Fundstelle und Begründung.“ Jeden Fund selbst nachprüfen, berechtigte beheben. Bei mehr als 2 echten Funden nach dem Beheben eine weitere Runde.
5. **Form:** Doc einmal komplett lesen (`read` als view): Tippfehler, falsche Sonderzeichen, zusammengelaufene Verse, kaputte Tabellen. PDF ansehen: Formeln gesetzt, Grafiken vollständig, Lösungen am Ende.

**Unsicher bleibt unsicher:** Was sich nicht sicher klären lässt, wird nicht als Tatsache hingeschrieben, sondern kommt in „Offene Fragen an die Lehrkraft“.

### 11.3 Checkliste vor dem Senden

- [ ] Material vollständig geprüft (11.1), alle Funde im Fehler-Abschnitt?
- [ ] Behauptungsliste abgearbeitet, alle Rechnungen mit Python nachgerechnet (11.2)?
- [ ] Zweitprüfung gelaufen, alle berechtigten Funde behoben?
- [ ] Erst Material gelesen, jede Seite jeder Quelle abgehakt, nichts aus dem Heft weggelassen?
- [ ] Stoffgrenze eingehalten (nichts nach der letzten Seite/dem letzten Kapitel), Seitenzahlen aus der Ausgabe des Schülers, keine geschätzt?
- [ ] Konventionen, Schemata, Musterlösungen und Reihenfolge wie im Unterricht?
- [ ] Vorausgesetzte Grundlagen erklärt, jeder neue Begriff und Rechenschritt beim ersten Auftreten erklärt, jedes Symbol eindeutig?
- [ ] Nur Aufgaben, die dran waren; Erklärketten für jeden Vorgang?
- [ ] Jedes Thema abgedeckt, jede Lücke gemeldet, nichts außerhalb der Themen im Kern?
- [ ] Alte Arbeiten ausgewertet (falls vorhanden): Vorlieben als Lehrerhinweise, Schwachstellen als Fehlerfallen, Abschnitt und Übungen dazu?
- [ ] Inhalt im Wortlaut des Unterrichts; Buch-only-Inhalte gelb markiert oder weggelassen?
- [ ] Farben und Etiketten nach §4, Legende vollständig, Fettdruck sparsam?
- [ ] Jede Aussage mit Quellenmarke im einheitlichen Format; Hilfsmittel-Marken türkis, Wegweiser vorhanden, wenn Hilfsmittel erlaubt?
- [ ] Jede LaTeX-Formel vollständig, kein LaTeX im Fließtext?
- [ ] „Auf einen Blick“ vorhanden, Länge je Thema passend zu Umfang und Relevanz (§5), Absätze ≤ 3 Sätze?
- [ ] Skizzen aus den Notizen und Pflicht-Skizzen als Grafik da, Achsen beschriftet, nichts überlappt, per Screenshot geprüft?
- [ ] Übungslösungen und Selbsttest-Antworten zugeklappt?
- [ ] Doc einmal komplett gelesen (`read` als view): Tippfehler, falsche Sonderzeichen, zusammengelaufene Verse?
- [ ] PDF gerendert, **jede Seite** angesehen (Rand, Zeichen, Tabellen) und geliefert?

**Abschluss-Bericht an den Nutzer** (3–5 Sätze): was abgedeckt ist, wie geprüft wurde (nachgerechnet, Zweitprüfung), welche Fehler im Material korrigiert wurden, welche Themen nur aus dem Buch stammen, was offen blieb (fehlende Notizen, unleserliche Stellen, ungeprüfte Seitenzahlen, Fragen an die Lehrkraft), was nicht aus dem Material stammt und selbst nachgeprüft werden sollte, dazu Doc-Link und PDF.
