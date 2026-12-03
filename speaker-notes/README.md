# Speaker Notes

This skill writes glanceable speaker notes (Sprechnotizen) for talks, pitches
and school presentations, in German or English. The notes are memory anchors,
not a script: one short, sayable line per bullet with one bold anchor word, so
the speaker glances down for a second and knows what to say next. It sticks to
the slides, fits the bullet count to the speaking time, writes co-speaker cues
and transitions, and parks extra facts in a short "if someone asks" list.

It triggers when an agent is asked for speaker notes, Sprechnotizen,
Stichpunkte zum Vortragen or notes for slides, when slides, a script or source
material should become notes to speak from, or when existing notes are too
long, too formal or read like a script.

## Install

```sh
npx skills add github.com/luisKisters/skills --skill speaker-notes
```

If the CLI is unavailable, clone or download the repository and copy the skill
directory into the agent's skills directory, for example
`cp -R speaker-notes ~/.codex/skills/speaker-notes`.
