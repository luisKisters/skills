# Global Instructions

My personal agent instruction files. They are NOT the conventions for this repository (those are in the root `AGENTS.md`).

- `AGENTS.md`: global communication rules. Install it at `~/.codex/AGENTS.md` and symlink it: `ln -s ~/.codex/AGENTS.md ~/.claude/CLAUDE.md`.
- `t3-scratch-AGENTS.md`: rules for T3 Code threads with no project. Install it at `~/.t3/scratch/AGENTS.md` and symlink it: `ln -s AGENTS.md ~/.t3/scratch/CLAUDE.md`.

Do NOT use `@path` imports here. Claude Code skips imports of files outside the project until you approve them, and T3 Code sessions never show that prompt. The model then sees only the literal `@...` line.
