# learning-podcast

Turns a written podcast script with `[PAUSE n]` markers into one `.m4a`, locally on Apple Silicon with OmniVoice (MLX).

- One cloned voice for all blocks, chosen with an instruct such as `male, low pitch`.
- Pauses become real silence and are never read aloud.
- Hits a target total length and quiz length.
- Checks difficult words with local speech recognition. Fixes their pronunciation without changing the script.

**Triggers:** "make a podcast from this script", "Lern-Podcast", "vertone das Skript", "regenerate the podcast with another voice", "fix the pronunciation in the podcast".

**Needs:** Apple Silicon Mac, `ffmpeg`, Python with `mlx-audio>=0.6.9`.

**Install:**

```bash
npx skills add github.com/luisKisters/skills --skill learning-podcast
```
