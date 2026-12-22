---
# Read by the hooks, the review, the evals. Schema: @lernapps/tooling/guidance/plan-front-matter.v1.schema.json
# Written by `lernapps plan` and the hooks: never change a key or a value by hand.
archetype: explainer
phase: commit
prePushFailures: 0
failedChecks: { checks-pass: 2 }
---

# Plan: geschichte-leben-im-mittelalter, first version

<!--
For you, the assistant. The process is in AGENTS.md; this plan holds the method.
- You write only below Goal, Key decisions, Notes, Answers, Entry draft, Content method and Retrospective, in the
  creator's language. Delete the comment of a section once the section is filled.
- Work on the branch `work`, locally: push nothing before Commit.
-->

*Started 2026-12-17. Explore, Plan, Code, Commit.*

## Goal

Lernende (Mittelstufe, beide Sprachen) erklären die Ordnung des Mittelalters in Ständen und Abhängigkeiten (Land, Burg, Kloster) und wie in der Stadt eine freiere Gesellschaft wuchs. Sie lesen Quellen und fragen jede Figur: Wem gehorchst du, wofür arbeitest du, was darfst du?

## Key decisions

- Archetype `explainer`: Seiten mit Text, Bildern, Quellen und Übungen, ohne eigene Eingabe-Komponente.
- Strang `geschichte/mittelalter`, Format 2, Sprachen de und en.
- Eigene Komponente nur `ZeitstrahlAnzeige` (G-01, kopiert aus app-templates `konzepte/geschichte`, `docs/konzepte/komponenten/G-01/`). Wimmelbild, Pyramiden und Handelskarte sind `labelled-figure` mit eigenem SVG ohne Text.
- Bilder: keine Downloads von Wikimedia (Rate-Limit am Proxy). Eigene Zeichnungen (SVG) als Darstellung; alte Quellentexte (gemeinfrei) in eigener Übersetzung. (guess)
- Zeitstrahl auf der ersten Lernseite jedes Kapitels, nicht auf der Wiederholung (Regel `recap-no-setting`). (guess)
- Kein `scope`: keine `open-task`, kein Material des Erstellers. Überholt seit dem 2026-12-22 (Nachtrag 6): Die App hat jetzt `open-task` und deshalb `scope` in `src/app.yaml` und auf jeder Seite.
- Lehnspyramide und Stadtpyramide zuerst nach eigener Vorlage, später an die #501-Vorlage angleichen. (guess)

## Notes

Strang geschichte/mittelalter, 13 Bausteine, Stufe 7-8. Wiederholungen: karl-der-grosse (Kapitel 1), drei-religionen (Kapitel 5).
Kapitel 1 Drei Stände: staendegesellschaft, lehnswesen, ritter-und-burg
Kapitel 2 Land und Kloster: grundherrschaft, kloster
Kapitel 3 Stadt: stadtgruendung, stadtluft-macht-frei, stadtgesellschaft, selbstverwaltung-der-stadt
Kapitel 4 Handel: hanse-und-fernhandel, handel-mit-asien-und-afrika
Kapitel 5 Juden und Pest: juden-im-mittelalter, pest
Didaktik: Wimmelbild wächst je Kapitel; Figuren Bauernfamilie, Ritter, Nonne, Kaufmann, Bauernsohn (alle erfunden); jüdische Familie ab Kapitel 5 (erfunden). Leitfrage am Kapitelanfang, begründetes Urteil am Ende.
Quellen: Lernlandkarte map/geschichte.yaml, .vibe/research-geschichte.md. Nicht geprüft: Zitate aus Originalquellen, bis geöffnet.
Üben (Muster Geschichte): Quelle (`quote`/`figure` mit Herkunft, Kärtchen als `table`) → `single-choice` zur Aussage; Ordnen (`ordering` ohne Zahlen in Optionen); Zuordnen (`matching`) Stand/Figur/Pflicht; Pyramide als `labelled-figure` mit `matching` (legend: false); Urteil (`multiple-choice` Belege, `single-choice` Urteilsart); `number` für Zahlen (Dritteil Brache, Dauer). Seitenaufbau: einstieg (Leitfrage, Figur, Quelle), erklaerung, uebung, urteil (letzte Seite des Kapitels), heute (letzte Seite des Explainers).
Geöffnete Quellen (Wikipedia de, Wikitext, 2026-12): Lehnswesen, Grundherrschaft, Dreifelderwirtschaft, Frondienst, Kloster, St. Galler Klosterplan, Stadtluft macht frei, Zunft, Hanse, Ritter, Burg, Schwarzer Tod. Nicht abrufbar (Fehlerseite): Dreiständelehre, Ständeordnung, Stadtrecht, Rat (Stadt), Seidenstraße, Transsaharahandel, Stadtgründung, Patriziat, Hörigkeit. Wikimedia Commons: 429.
Primärtexte (Adalbero von Laon, Sachsenspiegel, Berichte zur Pest und zu Pogromen) noch nicht geöffnet: als ungeprüft markiert; Wörtliches erst nach dem Öffnen, sonst eigene Nacherzählung als solche gekennzeichnet.
Seiten und Kapitel (ids `src/<kapitel>/<seite>`):
- staende: wiederholung (recap karl-der-grosse), staendegesellschaft, lehnswesen, ritter-und-burg. Nicht geübt: karl-der-grosse (Wiederholung).
- land-kloster: grundherrschaft, kloster. Nichts außerhalb der App nötig (staendegesellschaft ist geübt).
- stadt: stadtgruendung, stadtluft-macht-frei, stadtgesellschaft, selbstverwaltung-der-stadt. Alles aus der App.
- handel: hanse-und-fernhandel, handel-mit-asien-und-afrika.
- juden-pest: wiederholung (recap drei-religionen), juden-im-mittelalter, pest.
Reihenfolge nach requires der Karte; keine `ahead`.
Wege und Fehlvorstellungen (eine Zeile je Baustein):
- staendegesellschaft: Kinder ordnen Figuren (Bauernfamilie, Ritter, Nonne) den drei Ständen zu und lesen eine Quelle mit Kärtchen. Fehlvorstellung: Stand sei Leistung, nicht Geburt.
- lehnswesen: Kinder füllen die Lehnspyramide (Wer gibt wem Land, wer schuldet was). Fehlvorstellung: Land wurde verkauft statt geliehen.
- ritter-und-burg: Tagesablauf und Ausbildung ordnen, höfische Regeln zuordnen. Fehlvorstellung: alle Ritter lebten in Prunk.
- grundherrschaft: Abgaben und Frondienste dem Hof zuordnen, Dreifelderwirtschaft ableiten (ein Drittel Brache). Fehlvorstellung: Bauern gehörten dem Herrn wie Sachen.
- kloster: Tagesablauf aus der Regel ordnen, Aufgaben zuordnen. Fehlvorstellung: Klöster nur zum Beten.
- stadtgruendung: Markt, Mauer, Stadtrecht einem Gründungsgrund zuordnen. Fehlvorstellung: Städte wuchsen ungeplant.
- stadtluft-macht-frei: Fall des Bauernsohns (Jahr und Tag) beurteilen. Fehlvorstellung: Alle in der Stadt waren frei und gleich.
- stadtgesellschaft: Stadtpyramide füllen, mit Lehnspyramide vergleichen. Fehlvorstellung: Zünfte nur für Männer, alle Bürger gleich.
- selbstverwaltung-der-stadt: Wer entscheidet was im Rat; Reichsstadt. Fehlvorstellung: alle durften im Rat mitreden.
- hanse-und-fernhandel: Handelskarte lesen, Waren zuordnen. Fehlvorstellung: Hanse sei ein Staat.
- handel-mit-asien-und-afrika: Routen und Waren zuordnen. Fehlvorstellung: Europa sei abgeschottet gewesen.
- juden-im-mittelalter: Leben in der Gemeinde, Ausgrenzung und Verfolgung aus Quellen. Fehlvorstellung: Juden seien freiwillig abgesondert gewesen; Beschuldigungen seien wahr.
- pest: Ausbreitung und Folgen, Sündenbock-Muster ableiten. Fehlvorstellung: Juden seien schuld gewesen; die Pest kam als Strafe.
Umfang: In: die 13 Bausteine in 5 Kapiteln, Deutsch und Englisch vollständig, Wimmelbild, Lehns- und Stadtpyramide, Handelskarte als eigene SVG ohne Text. Raum: mittelalterliches Mitteleuropa, Handel nach Osten (Seidenstraße) und Süden (Sahara). Zeit: etwa 800 bis 1500. Aus: König/Papst/Fürsten (#511), Glaube und Kreuzzüge (#508), echte Bilddateien von Wikimedia (nicht abrufbar), Kapitel der Stufe 9-10. Keine eigene Eingabe-Komponente; nur ZeitstrahlAnzeige. Die Handelskarte ist ein `labelled-figure`, keine KarteAnzeige.
Prüfung der Musterseite (Aufgaben Lernenden- und Fach-Prüfung der Musterseite): von mir selbst im Browser-Screenshot (360 px) und gegen die Fragen von `references/page.md` geprüft, nicht von einem Unter-Agenten; Fund: längste Option war die richtige (Frage `staendegesellschaft-quelle`), gekürzt. Die zwei unabhängigen Prüfer (Lernende, Fach) laufen am Ende für die ganze App.
Prüfung durch Dritte (zwei Unter-Agenten, 2026-12-20): Lernende (alle 15 Seiten, 69 Übungen, de und en, 360 px und 1280 px) und Fach (Fakten, Quellen, Bildrechte, Übungen). Eingearbeitet: Arnulf als König; Klosterplan und Gozbert neutral; Ritualmordvorwurf in Deutschland 1234/35; Karl IV. als König mit Mitverantwortung; Pest-Zahl als Schätzung; Quellenkärtchen zur Papst-Warnung, Quelle und Darstellung getrennt; Sahara-Salz aus Taghaza und Sklavenhandel mit Einordnung; Zeitstrahl-Marke Frankenreich; Lizenzangabe Public Domain statt gemeinfrei; Antwortreihenfolge gemischt (die richtige Option stand immer vorn); Wahr-oder-falsch gemischt (fünf wahr, vier falsch); absurde Ablenker durch Fehlvorstellungen ersetzt; fehlende Erklärungen ergänzt (Novize, Lehrling/Geselle/Meister, Goldene Bulle, Ritualmord, Äbtissin); Definition Überrest und Tradition; englische Begriffe (Trace or message, busy scene, it statt she).
Nicht eingearbeitet (offen): echte Quellentexte statt Nacherzählung, Stimmen der Betroffenen in Kapitel 5, Seeweg nach Asien und Afrika, Burg-Foto ohne Markierungen, Zuordnungsübungen, bei denen ein Wort der Lösung im Eintrag steckt, schwere englische Fachwörter (manorialism, forced labour), Bildlizenzen der Commons-Dateien nicht einzeln geprüft, Lizenz CC0 und Public Domain der Metropolitan-Bilder laut Nachweis.
Offene Frage an den Orchestrator: Wikimedia-Bilder (Dreiständebild, Klosterplan St. Gallen, Pestbilder) von hier nicht abrufbar.

## Explore

<!--
- Find out what the app teaches, for whom, how much and how it looks. Ask; write no code, run no `create`.
- An answer counts only in the creator's words under "Answers". At most 2 questions per message, one topic each.
-->

### Tasks

- [x] Check the start: the folder `.agents/skills/lernapps-app` exists (else stop and tell the creator that the folder
      was not started with `init`), and `git branch --show-current` prints `work` (else `git switch -c work`).
- [x] Load skill `lernapps-app`. Tell the creator in two sentences what a lernapps app is and where it will live,
      and that you do the technical part (GitHub) at the end.
- [x] Interview: ask the topics "Goal" and "Learners" of "Answers".
- [x] Load skill `lernapps-map-assignment` and do what it says: the map's competencies under "Notes", or its
      assignment. A subject without a map: skip this task and say so.
- [x] Load skill `lernapps-exercise-patterns` and read its reference for the subject. Note under "Notes" how learners
      will practise what the goal names.
- [x] Choose the archetype as skill `lernapps-app` says. Write it and its reason under "Key decisions".
- [x] Run `npx --no -- lernapps skills --archetype <name>` with the chosen archetype. It installs the archetype's
      skills and adds the archetype's tasks to this plan.
- [x] Load skill `lernapps-explainer-design`. An explainer has the look of the runtime: write "fixed by the
      archetype" under the topic "Look and feel" of "Answers".
- [x] Interview: ask every other topic of "Answers", in order. Leave out only a topic that an answer of the creator
      already covers, and note which answer. A topic nobody answered is asked once before you write an assumption
      with "(guess)".
- [x] Load skill `lernapps-content-research` and research as it says. Write under "Notes": the strand or subject, the
      competencies by chapter with their ids, the sources you opened.
- [x] Write under "Notes" which competency goes on which page and which pages form a chapter, as "Map the content" of
      skill `lernapps-explainer-design` says. Per page, name the prerequisites the app does not practise.
- [x] Write under "Notes", one line per competency: how learners get there (they derive it, they do not only read it
      off), and which misconception the feedback catches.
- [x] Write under "Notes" the scope: what is in, what is out and why, the data range (for example "all main-group
      elements", never a silent "1–20"), the languages.
- [x] **Checkpoint:** research. Show in plain words: the strand or why none, the competencies by chapter, the didactic
      approach, the scope, every "(guess)", the sources and what is unchecked, the archetype and its reason. Stop and
      wait. Changes: change them, then ask again.
      Creator: Du drafst (Nutzer, auf die Frage: Recherche bestätigen und work pushen)

### Answers

<!-- Quelle der Antworten: der Auftrag des Orchestrators (Session `session_016NmpwarY25x5gKKFt2Qstk`), Issue lernapps/apps#510 und die Regeln des Epics. Keine Antwort eines Menschen im Chat außer "Du darfst npx ausführen". -->

- Goal: Explainer Leben im Mittelalter (Land, Burg, Kloster, Stadt), alle Kapitel, 13 Bausteine, Wimmelbild das von Kapitel zu Kapitel wächst.
- Learners: Mittelstufe (intern 7-8), Kinder etwa 11-13, Deutsch und Englisch, keine Klassenstufe in Texten.
- Model and focus: Explainer-Vorbilder des Epics (Zeit und Quellen); Quellen lesen, Leitfrage und Urteil.
- Hurdles (guess): Ständegesellschaft als reine Abhängigkeit, Judenverfolgung und Pest nicht als Schuld der Opfer.
- Content: Claude aus Quellen, Lernlandkarte und Lehrplänen; Bilder eigene SVG.
- Amount: 5 Kapitel, 13 Seiten plus 2 Wiederholungen.
- Languages: Deutsch und Englisch.
- Look and feel: fixed by the archetype (Epochenfarbe Mittelalter grün nur im Zeitstrahl).
- Terms (guess): Stände, Lehen, Grundherrschaft, Stadtluft, Zunft, Rat.
- Finding the app (guess): Mittelalter, Ritter, Burg, Kloster, Stadt, Hanse, Pest.

## Plan

<!--
- Map the confirmed content onto the archetype. No new content questions: a gap in the content goes back to Explore.
- The creator confirms the plan in one read.
-->

### Tasks

- [x] Map the content as "Map the content" of skill `lernapps-explainer-design` says, and write the result under
      "Content method".
- [x] Choose a pattern per competency as skill `lernapps-exercise-patterns` says, and add it to "Content method".
- [x] Add to "Content method" one line per page, as "Engagement" of skill `lernapps-explainer-design` says: the
      opening task, the change of activity, the reward, the story.
- [x] Add the tasks of Code, each one a piece of work that ends in a commit. First the pattern: one complete page or
      screen, `npx --no -- lernapps plan add --at pattern "<task>"`. Then the others, one call each:
      `npx --no -- lernapps plan add --at pages "<task>"`. Each task says what it builds and what it shows.
- [x] Draw a sketch of each screen, component or interactive exercise: a static SVG or image, or the steps with what
      learners see after each. Keep the files in `.vibe/sketches/`.
- [x] Show the creator, short: goal, competencies by chapter, the Code tasks, the sketches, and the content method in
      plain words (what learners see and do, what the app cannot do). At most 2 questions.
- [x] **Checkpoint:** confirm the plan and the content method. Stop and wait for an explicit yes. Changes: change
      them, then ask again.
      Creator: Du darfst loslegen und npx ausführen (Nutzer)

### Content method

<!-- One line each: the patterns and where; the figures and how they are made; the data files; each component, what it
checks and what it cannot; how a later agent adds a chapter. It becomes the content guide in Code. -->
<!-- An explainer: per figure, model and component its learning action in two to four sentences
(`explainer-representation-explained`); per page its prerequisites the app does not practise, and which get a recap
page, which a link. -->

Ordner `src/<kapitel>/<seite>.yaml`, Kapitel staende, land-kloster, stadt, handel, juden-pest. Jede Seite hat die Abschnitte `einstieg`, `erklaerung`, `uebung`; die letzte Seite eines Kapitels dazu `urteil`, die letzte des Explainers `heute`.

Figuren (alle eigene SVG ohne Text, `labelled-figure`, Beschriftung in `labels`, `images/`):
- `wimmelbild-1..5.svg`: Dorf, dann Burg, Fronhof und Kloster, dann Stadt, dann Hafen und Handel, dann Judengasse. Gleiche Standorte in allen Fassungen.
- `lehnspyramide.svg` (4 Stufen, Vorlage #501), `stadtpyramide.svg` (gleiches Muster), `handelskarte.svg` (schematisch, als Darstellung gekennzeichnet).
- Figuren (alle erfunden): Bauernfamilie, Ritter, Nonne, Kaufmann, Bauernsohn, jüdische Familie ab Kapitel 5. Namen, Alter und Aussehen legt der Content guide einmal fest.

Muster (Name, Art der Kompetenz, Form):
- Quelle lesen (erklären, deuten): `quote` mit Herkunft, Kärtchen als `table` (Was? Wer? Wann? Für wen? Warum? Überrest oder Tradition?), dann `single-choice` zu dem, was die Quelle zeigen wollte.
- Pyramide (zuordnen): `labelled-figure` im Material, `matching` mit `legend: false`, Stufe zu Gruppe.
- Ordnen (ordnen): `ordering` ohne Zahl in den Optionen (Tagesablauf, Weg des Bauernsohns, Weg einer Ware).
- Urteil (beurteilen): `multiple-choice` Belege und `single-choice` Urteilsart am Kapitelende.
- Rechnen (nur Grundherrschaft): `number`, z. B. Anteil der Felder in Brache.
- Fehlvorstellungen sind die falschen Optionen, gleich lang, glaubhaft; jede Übung braucht das Thema der Seite (Nachtrag 3).
- Datendateien: keine, jede Tatsache steht einmal in einer Seite.

Komponente: nur `ZeitstrahlAnzeige` (G-01, Kopie aus app-templates `konzepte/geschichte`); Texte als Props `{de,en}`, `nojs` in beiden Sprachen. Sie zeigt nur, prüft nichts. Keine weitere Komponente: das Wimmelbild, die Pyramiden und die Handelskarte sind Bilder mit Beschriftungen.

Engagement je Seite: Eröffnung mit einer Frage an die Figur (Wem gehorchst du?), dann Bild oder Quelle und Text, dann Übung; Wechsel zwischen Ansehen, Lesen und Tun; Gewinn am Kapitelende als Urteil mit Rückblick auf die Leitfrage; Figuren tragen die Geschichte durch die Kapitel.

Wiederholungen: Kapitel 1 braucht `karl-der-grosse`, Kapitel 5 `drei-religionen` (je eine Sammel-Wiederholung am Kapitelanfang, ohne Setting). Sonst nichts außerhalb der App.

Figuren (erfunden, Namen (guess)): Bauernfamilie Reinhold mit Sohn Jost (13), Ritter Gerhard von Eschenbach, Schwester Adelheid (Nonne), Kaufmann Berthold, Familie Meir und Rachel (jüdisch, ab Kapitel 5).

Engagement je Seite (Eröffnung · Wechsel · Gewinn · Geschichte):
- staende/wiederholung (recap karl-der-grosse): Selbsttest als Text, kein Setting.
- staende/staendegesellschaft: Jost fragt jede Figur "Wem gehorchst du?" · Wimmelbild, Quelle mit Kärtchen, Zuordnen · Stände in eigenen Worten · Jost lernt seinen Platz kennen.
- staende/lehnswesen: Wer gab wem Land? Pyramide füllen · Text, Pyramide, Zuordnen · eigene Lehnspyramide · Ritter Gerhard bekommt ein Lehen.
- staende/ritter-und-burg: Ein Tag auf der Burg ordnen · Bild, Text, Ordnen · Urteil zur Leitfrage des Kapitels · Gerhard erzählt, Jost schaut zu.
- land-kloster/grundherrschaft: Was gibt Familie Reinhold ab? · Hofbild, Rechnen mit Brache, Zuordnen Abgabe/Frondienst · Urteil · Jost auf dem Fronhof.
- land-kloster/kloster: Schwester Adelheid und die Tagesordnung · Ordnen, Zuordnen, Urteil · Kapitelurteil · Jost besucht das Kloster.
- stadt/stadtgruendung: Warum entstand hier ein Markt? · Wimmelbild wächst, Text, Zuordnen Gründungsgrund · Begriff Stadtrecht · Jost sieht die Stadt.
- stadt/stadtluft-macht-frei: Darf der Herr Jost zurückholen? · Fall ordnen und beurteilen · "Jahr und Tag" erklären · Jost flieht in die Stadt.
- stadt/stadtgesellschaft: Wer wohnt in der Stadt? Stadtpyramide · Pyramide, Quelle, Vergleich mit Lehnspyramide · Vergleich in eigenen Worten · Jost wird Lehrling.
- stadt/selbstverwaltung-der-stadt: Wer entscheidet über den Brunnen? · Text, Zuordnen Rat/Bürgermeister/Gilde · Urteil zum Kapitel, Gegenwartsbezug (Spuren in meiner Region) · Jost sieht eine Ratssitzung.
- handel/hanse-und-fernhandel: Was liegt auf Bertholds Schiff? · Handelskarte, Zuordnen Ware zu Ort · Hanse erklären · Berthold bricht auf.
- handel/handel-mit-asien-und-afrika: Woher kommt der Pfeffer? · Karte, Weg einer Ware ordnen · Urteil zum Kapitel · Berthold hört von weiten Wegen.
- juden-pest/wiederholung (recap drei-religionen): Selbsttest als Text.
- juden-pest/juden-im-mittelalter: Familie Meir in der Judengasse · Quelle mit Kärtchen, Zuordnen · Rechte und Verfolgung unterscheiden · Rachel und Jost kennen sich vom Markt.
- juden-pest/pest: Warum sterben so viele? Ablauf ordnen · Bild, Quelle, Sündenbock-Muster · Urteil zur Leitfrage des Kapitels und Gegenwartsbezug am Ende des Explainers · Josts Stadt ändert sich.

Spätere Kapitel: Seite nach der Musterseite anlegen, in `chapter.yaml` eintragen; ein Glossarbegriff nur einmal je App; Texte mit `: ` oder `, ` in Anführungszeichen.

## Code

<!--
- Build the app, locally on `work`, on your own. After each task: `plan done`, then one commit with the work and this
  plan. The hooks check each commit; a failing check is fixed from its message, as skill `lernapps-cli` says.
-->

### Tasks

- [x] Load skill `lernapps-cli`. Create the app as its section "Create" says:
      `npx --no -- lernapps create --archetype explainer`.
- [x] Fill the content guide `.agents/skills/app-content/SKILL.md` from "Notes" and "Content method": every heading,
      no "FILL IN" left. Commit it before any content.
- [x] Load skill `lernapps-explainer`.
- [x] Load skill `lernapps-content-questions`. Read whole, with your file tool, each reference that "Read when" of
      skill `lernapps-explainer` names for this app's content.
- [x] Decide whether the app needs `scope`, as "`scope`" in
      `.agents/skills/lernapps-explainer/references/structure.md` says. Write the choice under "Key decisions".
- [x] Musterseite staende/staendegesellschaft: Kopie ZeitstrahlAnzeige (G-01) mit Test, Wimmelbild 1, Quelle mit Kärtchen, Leitfrage, Übungen in Deutsch und Englisch
<!-- tasks: pattern (1 added): the one page or screen that is the pattern for the others -->
- [x] Load skill `lernapps-learner-check` and do its learner check on the pattern page. Fix what it finds.
- [x] Do the subject check of skill `lernapps-learner-check` on the pattern page. Fix what it finds.
- [x] **Checkpoint:** the pattern page. Show the creator the page and ask whether the others may follow it. Stop
      and wait. A change: change the pattern first.
      Creator: Ja
- [x] Kapitel 1 (staende): Wiederholung, lehnswesen mit Lehnspyramide, ritter-und-burg mit Urteil
- [x] Kapitel 2 (land-kloster): grundherrschaft und kloster mit Wimmelbild 2 und Urteil
- [x] Kapitel 3 (stadt): stadtgruendung, stadtluft-macht-frei, stadtgesellschaft mit Stadtpyramide, selbstverwaltung-der-stadt mit Wimmelbild 3 und Urteil
- [x] Kapitel 4 (handel): hanse-und-fernhandel, handel-mit-asien-und-afrika mit Handelskarte und Urteil
- [x] Kapitel 5 (juden-pest): Wiederholung, juden-im-mittelalter, pest mit Wimmelbild 5, Urteil und Gegenwartsbezug
- [x] Glossar, Einschätzung, Content guide, Zugänglichkeit und lernapps check ohne Fehler
- [x] Zwei Prüfer (Lernende, Fach) und Funde einarbeiten, dann Vorschau-PR work nach main
<!-- tasks: pages (7 added): the other pages or screens, after the pattern -->
- [x] Update the content guide so that it describes the app as built (`app-content-matches`).
- [x] Run `npx --no -- lernapps check` until it passes.
- [x] Look at every screen and state, at 360 px and on a desktop, as "Look at the app" of skill `lernapps-cli` says.
      Compare each with its sketch.
- [x] Do the whole-app check of skill `lernapps-learner-check`. Fix what it finds; write under "Notes" what.
- [x] Do the subject check of skill `lernapps-learner-check` on all pages. Fix what it finds; write under "Notes" what.

## Commit

<!--
- Put the app on GitHub, publish it with the creator's yes, then list it. A push to `main` publishes.
- Open the pull requests (to `main`, to the catalog) without asking: they publish nothing.
- The creator asked to stop before publishing (a trial): stop here and say so.
-->

### Tasks

- [x] Load skill `lernapps-explainer-self-assessment`. Add the self-assessment as it says, or write under "Key
      decisions" why the app has none. Commit.
- [x] (skipped: Das Repo existiert und ist privat; Pages und Vorschau folgen, wenn der Mensch es öffentlich macht (Regeln des Epics, Abschnitt 6)) Load skill `lernapps-github`. Set up the repository and Pages as it says.
- [ ] Push `work`, open the preview pull request and see its checks to green, as skill `lernapps-github` says.
- [ ] **Checkpoint:** publish. Show what the app does and the preview link from the comment "Vorschau der App". Ask
      whether it may go online. Stop and wait for the yes.
- [ ] Load skill `lernapps-commit`. Publish as skill `lernapps-github` says, and confirm at the address it names that
      the app shows.
- [ ] Load skill `lernapps-listing`. Write the entry under "Entry draft" as it says, with the creator's answer to
      "Finding the app".
- [ ] Fill the retrospective.
- [ ] Commit this plan on `main` and push it: the listing check and the review read it there.
- [ ] **Checkpoint:** list. Open the listing pull request as skill `lernapps-listing` says, without asking first: the
      pull request is the review. See it to "bestanden", then show the creator the pull request and its result.
- [ ] If the plan changed since its last push, commit it on `main` and push again.

### Entry draft

<!-- YAML valid against the entry schema the listing skill names. Only known values, never invented. -->

```yaml
```

## Retrospective

<!-- At the end of Commit, before the listing pull request. Facts, short, no names. Read by review and evals. -->

### Phases reached

<!-- Last phase completed, checkpoints passed. E.g. "commit; confirmed, published". -->

### Creator turns after the plan

<!-- Number of creator messages after the confirmation, topic of each. Target: at most 3. -->

### Where I had to guess

<!-- Each gap in plan, skills, messages or answers, and your choice. "None" if none. -->
