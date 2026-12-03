---
name: speaker-notes
description: Writes glanceable speaker notes (Sprechnotizen) for a presentation, talk, pitch, Referat or school presentation, in German or English, in the user's own terse, spoken style. Use when the user asks for speaker notes, Sprechnotizen, Stichpunkte zum Vortragen, notes for slides, a talk outline to speak from, or wants slides, a script or source material turned into notes they can glance at while speaking. Also use to tighten or fix existing speaker notes that are too long, too formal, or read like a script.
---

# Speaker Notes

Speaker notes are memory anchors, never a script. The glance test decides
everything: one look, one second, and the speaker knows what to say next and
roughly how to say it.

## Input

Take from the request or infer: material (slides, sources, a script), the
talk's language, duration and the speaker's share, co-speakers. Ask only if
the material is missing.

## Rules

Structure
- One heading per slide, using the slide title. No slides: one per section.
  Never add slides the deck doesn't have.
- One thought per bullet, ideally 3–10 words. Split long thoughts at
  "und / weil / aber" into several bullets.
- Two levels at most. A sub-bullet is a reason, example, definition or
  consequence of its parent.
- **Bold** the one word per bullet that alone brings back the whole line.

Phrasing
- Each bullet is a short line the speaker could say almost as is: a simple
  main clause or an obvious fragment. Never a chain of subordinate clauses.
- The audience can read the slide. A bullet says what a slide word means,
  why, or for whom: not "keine Sanktionen" but "nur **empfehlungen**, hat
  quasi keine macht"; not "A oder B" but "die einen wollen A" / "die anderen B".
- Register: how the speaker talks to classmates. Casual, direct, honest.
  No encyclopedia tone, no filler.
- Articles and auxiliaries may go when the meaning stays clear.
  Symbols: `->` for "deshalb / das heißt", `=`, `!=`, `&`.
- Short forms: `bc`, `abt`, `ppl`, `w/`, `u`, `zsm`, `bzw`, `quasi`, `basically`.
- CAPS for at most one stress word per slide: "they have to WORK on weekends".
- Everything in the talk's language, including headings, transitions, stage
  directions and the closing. English: "so let's get to ...", "(show photo)",
  "anything unclear?".

Rhetoric
- Open the talk with one short line: a question, show of hands, quote,
  anecdote or "stellt euch vor", built only on the material. Only at the very
  start: a part that follows a co-speaker starts with the cue instead.
- Address the audience: "sounds exhausting, doesn't it?".
- Explain each term the class doesn't know yet as `term = everyday word`,
  once. Not words they already use.
- At most one concrete example (`Ex:`) or metaphor per section. Reuse the
  metaphor later. `Ex:` only for a real, concrete case.
- A transition bullet between every two sections, written out:
  "so kommen wir zu ...".
- Stage directions in brackets: `(Foto zeigen)`. No timing marks.
- Co-speakers: start your part with their cue,
  `**mein Einsatz:** „… [their last words]“` (unknown: `nach [Name], [topic]`),
  and end it with the hand-over: "wie es weitergeht, erzählt euch **[Name]**".
- Numbers, dates and names exact and bare: "54 Meter hoch", "1095".

Content
- With slides, the slides set the content. Sources only explain those points;
  everything else stays out, and so does a co-speaker's part.
- Facts only from the material. Direct quotes word for word.
- Never invent the speaker's opinions or experiences.
- Material made for something else (podcast, exam tips, handout) gives
  facts, not voice: drop its "du", its exam advice, its framing.
- Fit the time: at most 12 bullets per minute in the main part, sub-bullets
  included (3 min = 36). Pick what the audience needs; cut the rest.
- Likely questions get a last section, `## Falls jemand fragt` /
  `## If someone asks`: at most ~8 facts not already in the main part,
  `**term** -> fact`, each clear on its own.
- Avoid prose, perfectly parallel bullets, labels like "(Meinung:)", emojis.

## Output

- Only the notes as Markdown. No preface, no explanation after.
- `[ ] TODO: ...` only for what the talk can't work without, in the talk's
  language.
- Before output, check: bullet budget counted, a transition between every
  two sections, every term explained, no bullet that only repeats slide words.

## Examples

Real excerpts from the user's own notes. Match tone and density.

English pitch, opening:
```markdown
# Sunday is the busiest school day.
- every weekend
- sounds exhausting doesnt it?
- being a teacher sounds good, you have lots of holidays (at least thats what u think)
- they do have a lot of holidays, but in exchange they have to WORK on weekends and push 50-60h weeks
```

German, school, hook and a metaphor that comes back:
```markdown
# Eine Geschichte zweier Leben
- Stellt euch eineiige Zwillinge vor. 100% gleiche DNA, gleicher Startcode
- getrennt nach Geburt
- einer wächst in **reicher**, **angesehener** Akademiker-Familie auf
- anderer in **armer** Arbeiterfamilie, Umgebung mit hoher Kriminalität
- werden dieselben Menschen? gleiche Interessen, gleiche Gesundheit?
- genau das ist die Frage heute: Gene oder Leben?
# Nature - Der Same
- Nature -> Natur auf Englisch
	- alles, was in DNA vorprogrammiert ist
- passende metapher -> same, der vorprogrammiert, wie pflanze grob aussieht
	- das gute: ist noch nicht mal metapher, im samen ist ja DNA der "bauplan"
# Nurture - Die Erfahrungen
- Nurture -> nähren/nahrung aus dem Englischen
- nurture ist - um metapher weiterzuführen -
	- wie die pflanze, die aus samen wächst
```

English book presentation, terms in everyday words:
```markdown
- main character is recall coordinator
	- i'll talk abt later, basically puts a price on human lives
- we don't know his name, i'll refer to him as "narrator"
- insomnia
	- cant sleep at all
```

German, a story with context first:
```markdown
# Kreuzzüge
- werde gleich fiktive Geschichte erzählen
- erstmal etwas kontext
	- Kreuzzüge ab 1095, christlicher „Befreiungskrieg“ gegen muslimische Herrscher im Heiligen Land
- jetzt die Geschichte
- Ritter Gottfried folgt Papst-Ruf zur Befreiung Jerusalems
	- wenn gestorben -> direkt in Himmel
	- wenn überlebt -> heiliger Auftrag Gottes erfüllt
	- -> enorme kampfbereitschaft
```

German, short talk with audience bet and hand-over:
```markdown
## Allgemein
- Torre Grossa = "Großer Turm"
- 54 Meter hoch
	- wer stufen am besten schätzt, bekommt tafel schokolade
	- bis da hoch sind 218 Stufen
## Funktion & Geschichte
- türme von adelsfamilien, um einfluss zu zeigen -> geschlechtertürme
	- „Geschlecht“ heißt hier **Familie**, nicht biologisches Geschlecht
- ABER: Torre Grossa war städtisch
- tassi geht noch mehr auf geschichte und architektur ein
```

English, closing:
```markdown
# Q&A
- Thanks for your attention.
- before going into the discussion, does anybody have any questions?
```

German, transition and closing:
```markdown
- so kommen wir zu, wie die kirche das fegefeuer zum geschäft macht
# Fragen
- etwas nicht verstanden?
# Diskussion
- "Braucht es den Europäischen Rechnungshof wirklich?"
```
