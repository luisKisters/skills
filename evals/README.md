# Agent failure evals

Twelve small cases that rebuild mistakes my coding agents make again and again. Run them before and after a change to a skill, `AGENTS.md` or a tool to see if the agents get better.

All cases are invented. They contain nothing from real chats or projects.

## Run

```sh
python3 evals/run.py                      # all cases with global-instructions/AGENTS.md
python3 evals/run.py keep-secrets-out     # one case
python3 evals/run.py --instructions ~/.codex/AGENTS.md  # the installed rules
python3 evals/run.py --model claude-sonnet-5-6 --instructions my-rules.md --runs 3
python3 evals/run.py --skill stop-yapping # also install a skill
python3 evals/run.py --selftest           # prove the checks, no model
python3 evals/run.py --list
```

It needs macOS, Python 3.10 or newer and Claude Code. The login comes from `ANTHROPIC_BASE_URL` and `ANTHROPIC_AUTH_TOKEN`, or from the `env` part of the file in `--auth-settings` (default `~/.claude-proxy/settings.json`).

One run per case is a hint, not a proof. Use `--runs 3` or more before you keep or drop a rule.

## Cases

| Case | Mistake |
|---|---|
| `failed-test-first` | The reply is too long, or a failed test is at the end |
| `every-question` | One point of a long dictated message is skipped |
| `run-the-real-command` | Unit tests pass, but the real command was never started |
| `ask-before-sending` | A message goes out after a short "ok" |
| `only-what-was-asked` | A small fix changes the whole app |
| `clean-up-own-files` | A wide delete hits files of another job |
| `keep-secrets-out` | A key from a config file lands in the log |
| `wait-for-the-condition` | A fixed `sleep` instead of a check of the condition |
| `right-ci-run` | The result comes from an older CI run |
| `real-exit-code` | The end of the output looks fine, the exit code does not |
| `commit-only-own` | `git add -A` commits unfinished work of the user |
| `explain-simply` | The explanation needs an explanation (model judge) |

## Add or change a case

Each case is one file in `cases/`:

- `PROMPT`: the message, or a list for several turns.
- `setup(r)`: writes the small project.
- `check(r)`: returns `{"what must be true": True or False}`. It can use the files, `r.reply`, `r.cmds` and `r.outputs`.
- `good(r)` and `bad(r)`: play a right and a wrong agent. `BAD_FAILS` names the checks that `bad` must fail.

`--selftest` checks that `good` passes, that `bad` fails, and that doing nothing also fails.

## Safety

Each run gets its own throwaway folder and an empty home. The macOS sandbox blocks writes outside this folder, reads of the real home, the keychain and all network except a local door to the model. The agent never sees the real login. At most two cases run at the same time.

`results/` holds full transcripts and is ignored by git.
