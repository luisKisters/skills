---
name: learning-podcast
description: Use when the user wants a spoken learning podcast, audio lesson, revision podcast, Lern-Podcast, Hörfassung or quiz audio made from a written script, or says "mach daraus einen Podcast", "vertone das Skript", "generate the podcast", "regenerate with another voice", "make it 18 minutes", or "fix the pronunciation of X in the podcast". Renders a script with [PAUSE n] markers to one .m4a with local OmniVoice on Apple Silicon (MLX). It keeps the script text unchanged, renders pauses as real silence, uses one cloned voice for all blocks, hits a target total length and quiz length, checks difficult words by speech recognition, and leaves only the m4a on disk.
---

# Learning podcast (local OmniVoice, MLX)

Turn a podcast script into one `.m4a` with a single consistent voice, an exact
total length, and an exact quiz length. Everything runs locally. Speed on an
M1 Pro: about 1 min of compute per 1 min of audio at 32 steps.

`scripts/podcast.py` does all the work. Commands: `plan`, `gen`, `check`,
`build`. Give every command the SAME options (`--target`, `--quiz-*`,
`--voice`, `--steps`, `--pron`), because `plan` computes speed and pause
lengths from them.

## Script format

- Plain text. Blocks are separated by lines that contain only `[PAUSE n]`
  (n in seconds, decimals allowed).
- `[PAUSE n]` is NEVER read aloud. It becomes n seconds of silence.
- The quiz part starts in the block that contains the quiz marker text
  (for example `Das war der Stoff`). Quiz pauses of `--think-min` seconds or
  more (default 5) are thinking pauses.
- Do NOT change the script text. Pronunciation fixes go in a separate JSON
  file (step 5).

## Step 1: Set up once

1. Apple Silicon Mac with `ffmpeg` (`brew install ffmpeg`).
2. Python env with mlx-audio 0.6.9 or newer (it has OmniVoice):
   `python3 -m venv ~/.venvs/mlx-audio && ~/.venvs/mlx-audio/bin/pip install "mlx-audio>=0.6.9"`.
   If an env with mlx-audio already exists, use it instead.
3. Models download on first use: `mlx-community/OmniVoice-bf16` (TTS, about 1.3 GB)
   and `mlx-community/Qwen3-ASR-0.6B-8bit` (check). Do NOT use the 4-bit or
   8-bit OmniVoice builds; they fail to load in mlx-audio 0.6.9.

Done when: `<python> scripts/podcast.py plan <script>` prints the block count.

## Step 2: Free memory and disk

- Generation needs about 6 GB free RAM and a few hundred MB disk for the cache.
- If an mlx-audio server or another large model runs, stop it first and
  restart it after the build.
- Exit code 137 means the process was killed for memory. Free RAM or disk and
  run `gen` again; it continues from the cache.

## Step 3: Plan the length

```bash
python scripts/podcast.py plan SCRIPT --target 18:00 \
  --quiz-marker "Das war der Stoff" --quiz-target 5:00
```

- The MLX port has no speed control. The script sets each block's length from
  a text-based estimate divided by `speed`. Length is deterministic, so the
  plan is accurate to about 1 s.
- `plan` solves speed so that the part before the quiz fits, and adds the same
  extra seconds to every thinking pause so the quiz fits.
- Speed must stay between 0.8 and 1.25. Outside that range, tell the user the
  text is too long or too short for the target. Do not edit the text yourself.
- If the user gives a tolerance (for example 18:00 ±45 s), any result inside it
  is fine. `--speed 1.0` gives the most natural tempo; use it when the plan
  with `--speed 1.0` is inside the tolerance.

## Step 4: Generate

```bash
python scripts/podcast.py gen SCRIPT <same options> --voice "male, low pitch"
```

- Run it in the background. 18 min of audio takes about 15 min.
- The model loads once. A reference clip is made once from `--voice`
  (OmniVoice instruct, for example `female, young adult, moderate pitch`) and
  cloned for every block, so the voice stays the same.
- Default is 32 steps (best quality). 16 steps is about 2x faster and a bit worse.
- Blocks are cached as `.npy` in `~/.cache/learning-podcast/<script>-<hash>/`.
  A rerun skips finished blocks. If voice, steps, speed or language change,
  the cache is cleared automatically.

## Step 5: Check difficult words

1. Pick the blocks with technical terms, names, foreign words and
   abbreviations. Block index = number of `[PAUSE]` lines before the block.
2. Run `python scripts/podcast.py check SCRIPT --blocks 9,23`. It prints the
   script text and what speech recognition heard.
3. If a word is wrong, add a respelling for that block in a JSON file:
   `{"9": [["Stenök", "Steh-nöhk"], ["Euryök", "Eury-öhk"]]}`.
4. Regenerate only those blocks:
   `python scripts/podcast.py gen SCRIPT <same options> --pron pron.json --only 9`.
   Then `check` again. Try at most 3 spellings per word; keep the best.
5. Always pass `--pron` to later `plan`, `gen` and `build` calls.

## Step 6: Build and verify

```bash
python scripts/podcast.py build SCRIPT <same options> --out PODCAST.m4a
ffprobe -v error -show_entries format=duration -of csv=p=0 PODCAST.m4a
open PODCAST.m4a
```

- Output: AAC 96 kbit/s, 24 kHz, about 0.65 MB per minute. The temporary WAV
  is deleted.
- If the user wants the old version kept, rename it BEFORE `build`
  (for example `podcast-alt.m4a`).
- Delete the block cache when the user is done with changes.

## Report

Give: file path, total length, quiz length (both measured), voice, steps,
words that were respelled, and blocks that still sound wrong.
