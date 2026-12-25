# Agent Skills

This repository is my personal collection of agent skills. Each skill packages focused instructions and any supporting resources an agent needs to carry out a repeatable workflow.

## ralphex-plan-writer

`ralphex-plan-writer` creates verification-first Markdown implementation plans compatible with Ralphex and executr. An agent should trigger it when asked to turn a PRD or brainstorming note into autonomous implementation tasks, plan a UI change, design an executr verification loop, or prepare a Ralphex-compatible plan. It decides how much plan the change earns before writing one, plans UI in HTML mockups with locked decisions before converting to Markdown, writes the verification while the code still does not exist, and validates the result with its bundled format checker. Install it with `npx skills add github.com/luisKisters/skills --skill ralphex-plan-writer`.

## hyperkey-setup

`hyperkey-setup` installs or configures Karabiner-Elements with a bundled Caps Lock Hyperkey and right Shift launcher mapping. An agent should trigger it when a user asks for this keyboard setup, wants Caps Lock to act as Hyper when held and Cmd+Tab when tapped, or wants right Shift to launch Cmd+Space or Raycast when tapped. It handles installation checks, safely copies the predefined rules, guides or automates setup where possible, and verifies both shortcuts. Install it with `npx skills add github.com/luisKisters/skills --skill hyperkey-setup`.

## stop-yapping

`stop-yapping` stops rambling while keeping responses short, clear, self-contained, and complete. An agent should trigger it when a user says the agent is yapping, rambling, too verbose, or unclear, or asks for shorter, direct, ADHD-friendly communication. If invoked alone, it answers the user's previous substantive message with these rules. Install it with `npx skills add github.com/luisKisters/skills --skill stop-yapping`.

## overnight-preflight

`overnight-preflight` proves a repository can run unattended before the user walks away, and surfaces only the decisions a human genuinely must make. An agent should trigger it when the user is about to leave a long autonomous run going, says they are going to sleep, worries about password prompts, expired tokens or permission dialogs stopping a run, asks for a readiness check, or hands a long task to subagents. It probes every external dependency for real rather than trusting configuration, times out every command, never prompts or uses `sudo`, classifies each result as OK, DEGRADED or BLOCKED, and refuses to ask about speculative risks. Install it with `npx skills add github.com/luisKisters/skills --skill overnight-preflight`.

## orchestrated-build

`orchestrated-build` executes a written implementation plan with a fleet of agents: one Opus 5 low subagent per vertical slice, each spawning Luna Max as a native Codex subagent through the Codex plugin, with regular check-ins, one review phase before the end-to-end phase, and a human-gated merge. Below roughly 50 changed lines it deliberately does not fan out at all. An agent should trigger it when a user asks to execute or ship a plan, delegate slices to subagents, parallelize a build, or supervise long autonomous runs. Install it with `npx skills add github.com/luisKisters/skills --skill orchestrated-build`.

## pr-insights-automation

`pr-insights-automation` makes a PR Insights style review pipeline automatic: a report on every pull request, published to a stable URL instead of a downloadable artifact, and an architecture graph that refreshes itself when a pull request merges. An agent should trigger it when a user asks to automate PR reports, publish CI artifacts to GitHub Pages, stop hand-running `refresh-docs`, auto-update an architecture graph, replace a label-gated report workflow, or turn on a CI analyzer safely. It keeps one constraint throughout: pull request code never runs in a job that has secrets or write permissions. Install it with `npx skills add github.com/luisKisters/skills --skill pr-insights-automation`.

## install-block-rm-hook

`install-block-rm-hook` installs and verifies a global Claude Code `PreToolUse` hook that blocks direct `rm` commands and points the agent to `trash <path>`. It permits `git rm` and the `rm` subcommands of npm, yarn, and pnpm. Install it with `npx skills add github.com/luisKisters/skills --skill install-block-rm-hook`.

## eliminate-the-correction

`eliminate-the-correction` turns a correction of the agent into a permanent fix. An agent should trigger it when a user corrects it, says it keeps repeating a mistake, or asks for a guardrail, rule, hook, lint rule, or regression test so the mistake never happens again. It names the class of mistake, then climbs a value ladder: categorically eliminate the problem through architecture or data structures, else make CI catch it with a lint rule or test, else write it into a skill or rule file, and treat human review as the failure case. Install it with `npx skills add github.com/luisKisters/skills --skill eliminate-the-correction`.

## publish-skill-to-skills-repo

`publish-skill-to-skills-repo` adds or updates a skill in this repository and verifies it before pushing. An agent should trigger it when asked to publish a skill, add a workflow to the skills repo, save a workflow as a skill for the repo, or update a skill in `github.com/luisKisters/skills`. It enforces the directory layout and frontmatter conventions, writes the short README and optional OpenAI/Codex metadata, lists the skill in the root README, validates the result, and commits and pushes on the correct branch. Install it with `npx skills add github.com/luisKisters/skills --skill publish-skill-to-skills-repo`.

## satire-supercut

`satire-supercut` makes a short, clearly labeled parody video (a YTP or sentence-mix supercut) in which a creator "says" a new script built only from their real words. An agent should trigger it when a user asks for a YTP, YouTube Poop, supercut, sentence-mix, or "make <creator> say <thing>" edit. It indexes auto-captions, downloads only the needed clip sections, finds clean cut points with ASR word timings and an audio energy profile, burns in captions and a `parody` tag, and verifies the final cut by transcribing it. It is for satire only: jokes must be obviously absurd and every frame is labeled. Install it with `npx skills add github.com/luisKisters/skills --skill satire-supercut`.

## designr

`designr` is a design workflow for agents: UI is designed in rounds in one interactive HTML mockup, with the real app at real size and a picker beside it. The agent builds 2 to 5 working options per decision, the user previews them on hover, picks and pastes notes back, and the agent locks the picks in a decision log. It then cleans the result up into a design system, checks alignment with built-in guides, and hands off design system files, a token-to-code map and a pixel compare of the app against the mockup. An agent should trigger it when asked to design or redesign an app, screen or style, show variants, lock a design, clean up a cluttered UI, make a design system, or build or check UI against a locked design. It uses tasteskill (`design-taste-frontend`) for the visual direction when installed, adds Agentation for notes on single elements, serves each mockup on a local server and sends a clickable link, works for any stack, and ships a starter mockup, templates and a filled Calendr example. Install it with `npx skills add github.com/luisKisters/skills --skill designr`.

## global-instructions

`global-instructions` is not a skill. It holds my personal global `AGENTS.md` and the rules for T3 Code threads with no project, with install paths in its README.

## evals

`evals` is not a skill. It holds small cases that rebuild repeated agent mistakes, so a change to a skill or to `AGENTS.md` can be measured. Run all cases with `python3 evals/run.py`.

## How to install a skill

Install one skill with `npx skills add <repo> --skill <name>`. For this repository, replace `<repo>` with `github.com/luisKisters/skills` and `<name>` with the skill name shown above.

If the CLI is unavailable, clone or download the repository and manually copy the selected skill directory into your agent's skills directory, for example `cp -R <skill-directory> ~/.codex/skills/<name>`.

## t3-chat-audit

`t3-chat-audit` audits all active T3 Code chats from the local state database, classifies stale chats (tests, greetings, duplicates, finished one-offs), applies hard safety gates such as no linked pull requests and no pending work, and archives only approved chats with a verified SQL update. An agent should trigger it when a user asks to review, tidy, prune, or archive their T3 Code chats or asks which chats are no longer needed. Install it with `npx skills add github.com/luisKisters/skills --skill t3-chat-audit`.

## interlinear-reader

`interlinear-reader` turns photos, scans or PDFs of a foreign-language text into one offline HTML file where clicking a word or short phrase reveals its translation above it and a button per sentence shows a natural full translation. An agent should trigger it when a user asks for a translation over every word, a click-to-reveal vocabulary reader, an interlinear or word-by-word translation, or wants to extend such a reader or restore its progress. Glosses are chunked so every reveal makes sense on its own, revealed items stay revealed with a timestamped log, and progress is saved in the browser and written back into the HTML file itself. Install it with `npx skills add github.com/luisKisters/skills --skill interlinear-reader`.

## speaker-notes

`speaker-notes` writes glanceable speaker notes (Sprechnotizen) for talks, pitches and school presentations, in German or English. An agent should trigger it when asked for speaker notes, Sprechnotizen, Stichpunkte zum Vortragen or notes for slides, when slides, a script or source material should become notes to speak from, or when existing notes are too long, too formal or read like a script. The notes are memory anchors, not a script: one short, sayable line per bullet with one bold anchor word, a bullet budget fitted to the speaking time, co-speaker cues, written-out transitions, and extra facts parked in a short "if someone asks" list. Install it with `npx skills add github.com/luisKisters/skills --skill speaker-notes`.

## learning-podcast

`learning-podcast` turns a written podcast script with `[PAUSE n]` markers into one `.m4a`, locally on Apple Silicon with OmniVoice (MLX). An agent should trigger it when a user wants a learning or revision podcast, an audio lesson or quiz audio made from a script, wants the podcast regenerated with another voice or length, or wants a mispronounced word fixed. It keeps the script text unchanged, renders pauses as real silence, clones one voice for all blocks, computes speed and thinking-pause lengths to hit a target total and quiz length, checks difficult words with local speech recognition, and leaves only the m4a on disk. Install it with `npx skills add github.com/luisKisters/skills --skill learning-podcast`.
