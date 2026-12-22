---
name: app-content
description: Use for any content work in this app - researching, writing, extending, correcting or reviewing its competencies, chapters, pages, rounds, questions, exercises, figures, terms or sources. This app's own content decisions; they take precedence over the generic lernapps content skills. Load it before you change any content.
---

# Content guide of this app

Explainer "Leben im Mittelalter: Land, Burg, Kloster und Stadt", strand `geschichte/mittelalter` (format 2), German and English, 5 chapters, 13 pages plus 2 recap pages. Part of the epic Geschichte (lernapps/apps#546), issue #510.

## Curriculum

- No Land, no class level in any text. Internally the band is 7-8 of the learning map `geschichte` (https://lernapps.net/apps/map/geschichte.json).
- Orientation only (the map gives the order, no Lehrplan needed): HE LP 8.1 and 8.2, BY G7 LB2 and LB4, NW IF3a and IF3b, as listed in the map comments.
- Rules of the epic (`regeln.md`, branch `konzepte/geschichte` of lernapps/app-templates) (Nachträge 1 to 6) come first: German in plain language with "du", English in plain English with "you"; no class level; `ordering` options hold no number; every page except a recap has a required exercise; each exercise needs the page's topic (no solving by language feel, signal words, the only long option or absurd distractors).

## Language rules (Nachtrag 6, for every new or changed text)

- Measure: good German after Wolf Schneider; the English follows the same rules. Short sentences, strong verbs, concrete words, no filler. A child understands the text without prior knowledge, and the same thing has the same name on all pages. Plain does not mean terse: two clear sentences are better than one dense one.
- Connections, not data: few numbers and names. Where two statements stand side by side, say how they are linked (because, therefore, still, yet).
- Show motives: where several parties take part in an event, say for each how they were placed, what they wanted and what drove them.
- One idea per paragraph, opened with what it is about. Key sentences and highlights sum up what was explained; nothing new and no hints.
- Every table, diagram and map gets one sentence of context: which question does it answer (in the caption or the text before it)?
- "Darstellung:" only next to a source (the text that sets a modern account apart from a source), never before explanations, tables or overviews. An overview says what it is ("In diesem Kapitel geht es um …").
- Where several parties act, the chapter ends with an open task: describe in your own words what the situation was and what made people act as they did; the sample answer gives the reasons from the chapter.

## Competencies

Chapter `staende` (Drei Stände: Beten, Kämpfen, Arbeiten)
- `staende/wiederholung` recap `geschichte/karl-der-grosse`: "Ich kann erklären, wie Karl der Große sein Reich regierte und verwaltete, zum Beispiel mit Pfalzen, Grafen und Königsboten."
- `staende/staendegesellschaft` (`staendegesellschaft`): "Ich kann die mittelalterliche Ständegesellschaft mit Geistlichen, Adligen und Bauern beschreiben."
- `staende/lehnswesen` (`lehnswesen`): "Ich kann das Lehnswesen erklären: wer wem Land gab und wer dafür Treue und Dienste schuldete."
- `staende/ritter-und-burg` (`ritter-und-burg`): "Ich kann das Leben von Rittern auf einer Burg beschreiben und erklären, was höfische Kultur war."

Chapter `land-kloster` (Auf dem Land und im Kloster)
- `land-kloster/grundherrschaft` (`grundherrschaft`): "Ich kann erklären, wie Bauern in der Grundherrschaft lebten und arbeiteten, zum Beispiel mit Abgaben, Frondiensten und Dreifelderwirtschaft."
- `land-kloster/kloster` (`kloster`): "Ich kann das Leben in einem Kloster beschreiben und erklären, warum Klöster für Glauben, Bildung und Wirtschaft wichtig waren."

Chapter `stadt` (Stadtluft macht frei)
- `stadt/stadtgruendung` (`stadtgruendung`): "Ich kann erklären, warum im Mittelalter Städte gegründet wurden und was eine Stadt von einem Dorf unterschied, zum Beispiel Markt, Mauer und Stadtrecht."
- `stadt/stadtluft-macht-frei` (`stadtluft-macht-frei`): "Ich kann erklären, warum das Leben in der Stadt für viele Menschen anziehend war („Stadtluft macht frei“)."
- `stadt/stadtgesellschaft` (`stadtgesellschaft`): "Ich kann die Gesellschaft einer mittelalterlichen Stadt beschreiben: Patrizier, Handwerker in Zünften, Unterschichten und Minderheiten."
- `stadt/selbstverwaltung-der-stadt` (`selbstverwaltung-der-stadt`): "Ich kann erklären, wie sich die Bürger einer Stadt mit einem Rat selbst verwalteten und was eine Reichsstadt war."

Chapter `handel` (Kaufleute und Fernhandel)
- `handel/hanse-und-fernhandel` (`hanse-und-fernhandel`): "Ich kann erklären, wie Kaufleute im Mittelalter Fernhandel trieben und sich Städte in der Hanse verbündeten."
- `handel/handel-mit-asien-und-afrika` (`handel-mit-asien-und-afrika`): "Ich kann beschreiben, wie Europa im Mittelalter über Handelswege zu Land und zur See mit Asien und Afrika verbunden war."

Chapter `juden-pest` (Juden in der Stadt und die Pest)
- `juden-pest/wiederholung` recap `geschichte/drei-religionen`: "Ich kann gemeinsame Wurzeln und Unterschiede von Judentum, Christentum und Islam beschreiben."
- `juden-pest/juden-im-mittelalter` (`juden-im-mittelalter`): "Ich kann beschreiben, wie Juden in mittelalterlichen Städten lebten und wie sie ausgegrenzt und verfolgt wurden."
- `juden-pest/pest` (`pest`): "Ich kann erklären, wie die Pest im 14. Jahrhundert die Menschen in Europa traf und warum sie Sündenböcke suchten."

Exercise ids: `<seite>-<kurzname>`, for example `staendegesellschaft-quelle`. The exact ids are in the page files.

## Content structure

- Folder `src/<chapter>/`, file `<page>.yaml`, listed in `chapter.yaml`; chapters listed in `src/app.yaml`.
- Section ids on every page: `einstieg` (Leitfrage as first text of the chapter's first page, figure or source), `erklaerung`, `uebung`. The last page of a chapter adds `urteil` ("Zurück zur Leitfrage": `multiple-choice` for evidence, `single-choice` for the kind of judgement) and ends with an `open-task` on the situation and motives (`urteil-staende-lage`, `kloster-lage`, `urteil-stadt-beschreiben`, `handel-lage-motive`, `pest-lage`). `heute` (link to the present) stands on `selbstverwaltung-der-stadt` and on `pest`, the last page of the explainer.
- Tutor scope: `src/app.yaml` has `scope` (`text`, `out`), so every page has `scope` too (all or none); a chapter `scope` is optional (only `staende` and `stadt` have one). Change a page's `scope` with its content.
- The first learning page of each chapter starts with `ZeitstrahlAnzeige`, then the Leitfrage. A recap page has no setting and no timeline (`recap-no-setting`).
- Page limits of the check: at most 350 words to read, at most 4 text blocks in a row, a figure, table or exercise within the first 4 blocks, at least four exercises (not all one kind).
- Story: Jost, a farmer's son (in English texts "peasant's son"), moves through the places of the Wimmelbild; each page ends with the next step. Characters are invented and carry the mark "erfunden".
- Sources are retellings in a `text` block ("Nacherzählung") or original pictures as `figure`, with a source card (`table`, rows Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition?). There is no `quote` block yet: use one (`origin`, `source`, `licence`) only for wording taken from an opened original. A modern account next to a source is marked "Darstellung:".

## Terminology

- Addressing: German "du", English "you". No class level, no "Schüler".
- Terms used: Stand/Stände (estate), Lehen (fief), Lehnsherr, Vasall, Grundherrschaft, Frondienst, Abgaben, Dreifelderwirtschaft, Stadtrecht, Bürger, Zunft, Rat, Reichsstadt, Hanse. English: estate, fief, lord, vassal, manor (manorialism), forced labour (corvée), dues, three-field system, town charter, burgher, guild, council, imperial city, Hanseatic League.
- Avoided: "Ritterzeit", "finsteres Mittelalter", "Leibeigene" as a catch-all (say what a person owed), "die Juden" as one acting group when the page is about people in a town.
- Glossary: each term once in the app, as `definition` on the page that first explains it. A term met on another page is explained in a short phrase and not defined again.
- Years: "800", "um 1450", "14. Jahrhundert"; English "AD 800" only where needed.

## Exercise patterns

- Quelle lesen: retelling or picture + source card, then `single-choice` on what the source wanted to show. Example: `staendegesellschaft-quelle`.
- Bild zuordnen: `matching` with `pairsFrom: material` and a `labelled-figure` (`legend: false`), marker to task and estate. Example: `staendegesellschaft-zuordnen`.
- Personen zuordnen: `matching`, a concrete person to their role or group, with a distractor. Examples: `lehnswesen-personen`, `stadtgesellschaft-pyramide`.
- Ordnen: `ordering`; the options contain no number of any kind; numbers go into the explanation. Example: `stadtluft-weg`.
- Rechnen: `number` (`grundherrschaft-brache`, `stadtluft-zeugen`, `pest-zehntel`).
- Urteil: `multiple-choice` evidence + `single-choice` kind of judgement.
- Wrong options are typical misconceptions (see the list in the plan, "Wege und Fehlvorstellungen"), of equal length, believable; each `info` says why it does not fit.
- No data files: each fact stands once in a page.

## Components

Wo eine Komponente zum ersten Mal vorkommt, steht eine kleine Szene: was man sieht, was man bedienen kann (hier: nichts anklicken). Spätere Seiten nennen nur die Aufgabe. Keine Markierung, kein Legendeneintrag, kein Begriff, den die Seite nicht braucht oder nicht erklärt. Kurven gibt es nicht.

| Name | Eingeführt auf | Bedienung | Begriffe | Beschriftungen |
|---|---|---|---|---|
| Zeitstrahl / timeline | `staende/staendegesellschaft` | nur ansehen | Zeitstrahl, dunkler Balken | „Nicht maßstabsgetreu“ / "Not to scale", Balken „Leben im Mittelalter“, „Das kennst du schon:“ / "You already know:", „Ausschnitt“ / "Close-up" |
| Wimmelbild / busy scene | `staende/staendegesellschaft` | nur ansehen; in `staendegesellschaft-zuordnen` je Nummer auswählen | Wimmelbild, Zahl | Zahlen nur für Dinge, die die Seite braucht; Familie heißt „Bauernfamilie mit Jost“; Bildtext endet „Eigene Zeichnung, erfundene Figuren.“ |
| Karte / map | `handel/hanse-und-fernhandel` | nur ansehen | Karte, Linie, Punkt | durchgezogen (blau) „Weg der Hanse“, gestrichelt (rot) „Seidenstraße“, gepunktet (grün) „Weg durch die Sahara“; „nicht maßstabsgetreu“ |
| Pyramide / pyramid | `staende/lehnswesen` | nur ansehen | Stufe; höher = mehr Macht, breiter = mehr Menschen; Lehnspyramide, Stadtpyramide | ▲ „Wenige Menschen“, ▼ „Die meisten Menschen“, Zahlen von oben nach unten |
| Weitere Schaubilder (Dreifelder, Klosteranlage) | `land-kloster/grundherrschaft`, `land-kloster/kloster` | nur ansehen | wie im Text der Seite | Zahlen mit Legende, Bildtext sagt „vereinfacht“ |
| Quellenkärtchen / source card | `staende/staendegesellschaft` (Überrest und Tradition vor dem Kärtchen erklärt) | nur lesen | Quellenkärtchen; Überrest / trace, Tradition / message | Bildtext „<Frage>? Quellenkärtchen zu …“; Spalten Frage, Antwort; Zeilen Was?, Wer?, Wann?, Für wen?, Warum?, Überrest oder Tradition? |

Eine Übung zielt nur auf einen Fehler, den die Seite vorher erklärt hat: Jede falsche Option lässt sich mit dem Text davor widerlegen.

## Figures

- Eigene Zeichnungen (SVG, ohne Text im Bild) liegen in `src/images/` und stehen in einem `labelled-figure` mit `labels` (`{ de, en }`); `source: eigene Zeichnung`, `author: Oliver Jägle`, `licence: CC-BY-4.0`. Erzeugt von Skripten in `.vibe/sketches/`: `wimmelbild.py`, `figuren-kapitel2.py`, `handelskarte.py`.
- Wimmelbild (gleiche Standorte in allen Fassungen): `wimmelbild-1.svg` Dorf mit Kirche, Felder, Fluss, Burg auf dem Hügel; `wimmelbild-2.svg` + Fronhof und Kloster; `wimmelbild-3.svg` + Stadt mit Mauer, Rathaus, Markt; `wimmelbild-5.svg` + Hafen und Judengasse. Die Marken stehen neben den Figuren, damit sie nichts verdecken; unten rechts liegt die Lizenzangabe über dem Bild. Maßgeblich sind die Seiten, `LABELS` im Skript hält dieselben Werte fest. Nach jeder Änderung bei 360 px im Browser ansehen, auch die Übung `staendegesellschaft-zuordnen`.
- Pyramiden: `lehnspyramide.svg` (4 Stufen) und `stadtpyramide.svg` (3 Stufen) nach der Vorlage aus dem Branch `vorgaben` (`konzepte/komponenten/pyramide/`). Marker zählen von oben nach unten; Randmarken ▲ (y 4) und ▼ (y 97) nur in der Erklärung. In einer Übung: `legend: false`, ohne Randmarken, und der `alt` nennt jeden Marker mit seinem Teil.
- Weitere eigene Schaubilder: `dreifelder.svg` (drei Felder), `klosteranlage.svg` (Schema eines Klosters, ausdrücklich nicht der St. Galler Klosterplan; Schlafsaal und Speisesaal sind gezeichnet, aber nicht beschriftet), `handelskarte.svg` (schematisch, nicht maßstabsgetreu; durchgezogen Hanse, gestrichelt Seidenstraße, gepunktet Sahara).
- Originalbilder (Nachtrag 4): als `figure` mit Nachweis (`source` URL, `author`, `licence`). Sie kommen von der Bilder-Session, Quelle `bilder/geschichte-leben-im-mittelalter/nachweis.yaml` im Branch `vorgaben`: `drei-staende.jpg`, `burg-eltz-postkarte-um-1900.jpg`, `moenche-choralbuch-initiale-1476.jpg`, `schedel-augsburg-1493.jpg`, `rathaus-bremen-obere-halle-ratsgestuehl.jpg`, `hansekaufmann-derick-berck-holbein-1536.jpg`, `katalanischer-atlas-mansa-musa.jpg`, `pest-tournai-1353.jpg`. Jüngere Bilder (Postkarte, Foto) sagen im Bildtext, dass sie keine Quelle aus dem Mittelalter sind.
- Nicht eingebaut: `monatsbild-juni-psalter-13jh.jpg` (Szenen kaum erkennbar), `hansestadt-danzig-langer-markt-um-1895.jpg`. Für Lehnswesen, Juden im Mittelalter und Handwerker fehlt ein freies Original: dort steht kein Bild.
- Erfundene Figuren: Jost (Bauernsohn, 13), Gerhard von Eschenbach (Ritter), Schwester Adelheid (Nonne), Berthold (Kaufmann), Rachel (jüdisch, 12, Familie Meir, handelt mit Stoffen). Nie Stereotype, nie Bilder historischer Personen als Zeichnung.
- Komponente: nur `ZeitstrahlAnzeige` (G-01) auf der ersten Lernseite jedes Kapitels (`massstab: gross`, `abschnitt` 800 bis 1500, `frueher` Rom und Frankenreich, `texte.ausschnitt` „Ausschnitt“ / „Close-up“). Die Dateien in `src/components/` sind eine Kopie der Vorlage aus dem Branch `vorgaben` (`konzepte/komponenten/G-01/ZeitstrahlAnzeige.*`): dort neu holen, nicht hier umbauen.

## Sources

- Lernlandkarte `geschichte`; `.vibe/research-geschichte.md` von lernapps/apps; Regeln des Epics (`regeln.md`, Nachträge 1 bis 6).
- Geöffnet und für Fakten genutzt (deutsche Wikipedia, 2026-12): Lehnswesen, Grundherrschaft, Dreifelderwirtschaft, Frondienst, Kloster, Regula Benedicti, Benediktiner, St. Galler Klosterplan, Stadtluft macht frei, Stadtrecht, Zunft, Patrizier, Freie und Reichsstädte, Hanse, Ritter, Burg, Transsaharahandel, Mansa Musa, Seidenstraße, Judenregal, Geschichte der Juden in Deutschland (Abschnitt Mittelalter), Judenverfolgungen zur Zeit des Schwarzen Todes, Schwarzer Tod, Adalbero von Laon, Statutum in favorem principum, Straßenname, Wormser Privileg (Juden). Nur Fakten, keine Sätze.
- Alte Quellentexte stehen als Nacherzählung (eigener Text, nicht der Wortlaut), nie als Zitat: Adalbero von Laon (um 1025), Urkunde Kaiser Arnulfs (893), Wormser Privileg (1090), Papst Clemens VI. zur Pest. Ein Zitat erst, wenn das Original geöffnet wurde.
- Ungeprüft: die Wiederholung zu Judentum, Christentum und Islam (Allgemeinwissen, kurz gehalten); Lizenzfelder der Originalbilder (laut Nachweis nicht einzeln geprüft). Wikimedia Commons ist von der Bauumgebung aus nicht erreichbar.

## Adding a chapter or round

1. Pick the competency in the learning map; take its id and "Ich kann" sentence unchanged.
2. Read "Language rules" above. Create `src/<chapter>/<page>.yaml` after the model page `src/staende/staendegesellschaft.yaml`; list it in `chapter.yaml`, a new chapter in `src/app.yaml`.
3. Write German and English together; every learner text is a map `{ de, en }`; quote texts that contain `: ` or `, `.
4. Add a figure in `src/images/` (no text inside) and its `labels`.
5. One definition per term, once in the app. Give the page its `scope`; keep the `urteil` section and its `open-task` on the last page of the chapter.
6. 1 bis 3 ihrer Übungen in `selfAssessment` der `chapter.yaml` aufnehmen, wie Skill `lernapps-explainer-self-assessment` sagt (Übungen, die ohne die Seite verständlich sind, möglichst keine ratbaren).
7. Run `npx vp check --fix`, `npx vp build`, then `npx --no -- lernapps check`; commit on `work`.

## Rules learned from mistakes

- Flow-Map `{ de: ..., en: ... }` mit Komma oder Doppelpunkt im Text: in Anführungszeichen setzen, sonst bricht der Build (Fall `Er lebt unerkannt in der Stadt, bis ...`).
- Ids nur mit Kleinbuchstaben a bis z, Ziffern und Bindestrich, keine Umlaute (`kloster-versprechen`, nicht `kloster-gelübde`).
- `labelled-figure` im Material einer Übung: der `alt` muss jeden Marker mit seinem Teil nennen, auch bei `legend: false`.
- Eine leere Kopfzelle in `table` bricht den Build: jede Kopfzelle hat Text.
- Höchstens 350 Wörter in Aufgaben, Erklärungen und Rückmeldungen je Seite; mehr als 3/4 ratbare Auswahlfragen oder gleiche Übungsarten auf der Hälfte der Seiten lösen Funde aus: `number`, `ordering` und `matching` mischen.
- Die Reihenfolge der Optionen mischen: die richtige Option steht nicht immer vorn, bei „Wähle alle“ nicht immer die richtigen zuerst. Wahr-oder-falsch mit wahren und falschen Sätzen mischen, ohne Signalwörter wie „alle“, „nie“, „wie Sachen“.
- Jede Übung muss das Thema der Seite brauchen (Nachtrag 3): falsche Optionen sind typische Fehlvorstellungen, gleich lang, glaubhaft.
