# Status

Updated 2026-12-31. All four modes are in, with a router, reduced forms and one host file
per host.

Run today besides the sections below: the automated tests (81, Linux), and
`claude plugin validate` plus a plugin install into an empty home with Claude Code 2.1.358.
The Hermes picker plugin's record from before the move is in its README; here only its
stubbed tests have run. The standalone Bot's runs are in
[its own record](runs-standalone-bot.md).

On 2026-12-31 the standalone Swarm's last board fix came over (a folder with a dot in its
name now overlaps a pattern inside it, and "no minor issues" no longer refuses a pass),
and the any-model Hermes plugin moved in from tdotlab/teamwork. 82 tests pass on Linux,
and the plugin's 9 with Hermes's Python. `hermes plugins install` from its new path worked
into an empty home. No model has run either change.

## Codex, all four modes

2026-12-26, `ae95b2c`, Codex CLI 0.180.0, `codex exec` with `gpt-6-luna` at high effort,
Linux. One small job (two modules with tests) per mode. All four passed their tests when
rerun: Swarm in Full with the board, Orchestrator, Bot in Relay (exec has no thread
tools) and Teamwork flat, where a reviewer caught an integer overflow that was fixed.

Two faults: Orchestrator started its builder on `gpt-6.2-sol`, a stronger model, and Bot
ended by offering to let the user open a bot. The wording for both was changed
afterwards and no model has run it.

2026-12-31, main `632bc4f`, Codex CLI 0.180.0, `codex exec` with `gpt-6-luna` at max
(R050-R051, brain test log). Swarm (R050): the lead and three sub-agents all ran on
Luna at max, from Codex's session records; 11 tests pass. The model hold works.
Bot (R051): the same offer came back, naming `/subagents`. The host note said the user
could open sub-agents with `/subagents` even under `codex exec`, and the Relay rule was
one bullet near the end of `modes/bot.md`. Both now say no command that opens a bot
applies there. Not yet rerun: the rerun needs a new Codex sign-in.

## Orchestrator's self-check and Codex effort

2026-12-31. R054 (main `9fdebe1`, Codex 0.180.0, `gpt-6-luna` at max) failed twice over:
the planner reported the builder's "Ran 11 tests, OK" without running them, and the builder
ran at medium effort.

The effort cause is in Codex's source (`rust-v0.180.0`, `core/src/agent/child_config.rs`)
and its sub-agent docs: a spawn that names a model and no effort gets that model's default.
The Codex notes now say to name both or neither.

No single line was found that told the planner to skip the check. Its rule was one sentence
with a way out, the builder's prompt asked it to send the output back, and the final report
looked the same either way. The builder is now asked for passed or failed only, and the
report has a line per check that says who ran it.

R055, Hermes `fa0f875`, one-shot, `nvidia/nemotron-3.5-super-vl:free`, a small two-module
job: the old text did not fail here (two runs used the mode and both planners ran the
tests; a third did the job alone), so this shows no harm, not a fix. With the new text five
planners ran the tests and four wrote the report line. The builder sent the test count back
anyway in all five, so withholding the output did not work on this model.

2026-12-31, `99d1aa3` on Codex 0.180.0, `codex exec` with `gpt-6-luna` at max.
Orchestrator three times: every planner ran the tests itself, but the builder stayed on
Luna at max only once. One planner named its own model at medium, one picked
`gpt-6.2-sol` at low. Teamwork, flat, ran through its final audit with all 11 agents on
Luna at max. One of its checkers passed a file that sat in the run folder instead of
the project; the lead caught it.

Orchestrator's model step then changed so the host file decides, and ran three more
times. Both builders ran on Luna at max, though one planner still listed models first.
The third planner called the job tiny and built it itself. Neither report from the two
runs with a builder used the line per check that was asked for.

The checker brief then gained a line: a product that isn't at its path in the project is
a FAIL. Planted fault, three checkers for each text, with a correct `slug.py` that sat
only in the run folder. With the line all three failed it as missing. With the old text
one did; the other two reviewed the copy, and one of those passed it.

## Router, Orchestrator and Bot

2026-12-26, `9deb2e9`, Hermes `fa0f875` in a Linux cloud container, one-shot, with
`nvidia/nemotron-3.5-super-vl:free` for the lead and every sub-agent.

| What | Result |
| --- | --- |
| Router, five requests, dry | Each picked the expected mode and form, and read that mode file and the Hermes notes |
| Orchestrator, a small function with tests | One builder. The planner read the files back but took the builder's test output without rerunning it. 5 tests pass when rerun |
| Bot, Relay form, a function and its tests | Said why it was Relay, two sub-agents, a file each, and the lead ran the tests itself. 6 tests pass when rerun. A first `delegate_task` call with `tasks` as a string started nothing |

The wording about rerunning checks, about one-shot Relay bots and about `tasks` and
Freebuff was changed afterwards and no model has run it. Bot's Full form has not been run
from Vesp.

## Run as Vesp

Claude Code 2.1.358, Haiku 5.5 for the lead and every member, one-shot (`claude -p`),
Linux. One job each: two unrelated modules with tests. Relay and Solo were forced by
taking tools away, not run on a real chat app.

| Form | How forced | Result |
| --- | --- | --- |
| Full | nothing removed | Two workers and a verifier on the board. The verifier failed one module, the worker fixed it, the verifier passed it. 34 tests pass when rerun |
| Relay | no Bash | Said so up front and at the end, claimed nothing as run. 16 tests pass when rerun |
| Solo | no sub-agent tool | Said so up front and at the end, called it a self-check |

The first Relay run didn't re-check a fix, though it admitted that. The wording was
tightened and the second run did.

### After merging the host notes

Same setup and job, Full form only. The lead read `modes/swarm.md` and
`hosts/claude-code.md`, took no Teamwork or Bot step, and ran two workers and a
verifier, which found no rule broken. 22 tests pass when rerun.

Haiku 5.5 was also given the router, Swarm mode and the Hermes or Muse file, and asked
what it would do as lead there. It followed the Swarm steps and asked none of
Teamwork's setup questions. That is a reading check, not a run on either host.

### Research on the board

Same setup, Full form: two read-only researchers and a verifier checking wrong notes
against a small project. The verifier's verdicts on them were recorded: one held for a
missed case, the researcher added it, and both passed. All the wrong notes were found.
One researcher's goodbye after its pass made `done` call it unchecked. That was changed
afterwards and only the automated tests have covered the change.

### Reports from two other hosts

Both on 2026-12-26, on a research job, before the fixes that follow them. The details are
each run's own account.

| Host | What happened |
| --- | --- |
| Muse | Full form, with a working board: five workers and a verifier in waves. All five verdicts were refused because the workers owned no files, and `done` didn't flag their findings as unchecked. A safety check stopped the run three times until the user clicked |
| Meta AI app | Relay form: sub-agents' files arrive only when they finish, and `board.py` couldn't be copied in. 44 sub-agents, at most 16 at once, one level deep |

Fixed since: research can be checked on the board, the Meta AI app is sent straight to
Relay with 16 members, and the Muse notes warn about clicks and checkers that can see
the conversation. Neither host has run the fixed version.

### Gemini app and Antigravity, and the fixes after them

All on 2026-12-26, research jobs, on `2510495` or `2450dcb`, each the run's own account
unless said otherwise.

| Host | What happened |
| --- | --- |
| Gemini Chat | Refused to load the skill because it holds a script |
| Gemini Task | Full form with a working board. 10 sub-agents per user turn: all went on research, so the check was a self-check. `status <name>` and notes after `ended` and `drop` failed |
| Gemini Agent | Relay form, no shell. Same cap, same self-check |
| Antigravity CLI 1.6.4 | Full form, checked on disk. A separate checker failed five reports and passed them after fixes |
| Antigravity cloud | Full form. The checker passed a "not found" that the official docs answer |

Fixed since: the lead saves the checker's start under such a cap, the board takes those
arguments, `gemini` has a host file, there is a script-free zip, and a checker has to
search for itself before passing a "not found". Apart from the Gemini Chat run below,
neither the Gemini app nor Antigravity has run these fixes, and no run has tried the
new cap rule.

One Claude Code check of the last one, Haiku 5.5: a checker was given a planted report
with a wrong "not found" over three small files. It caught it and said what it had
searched. A second checker on the old board text caught it too, so this shows the new
line does no harm, not that it helps.

Gemini Chat was then tried with the script-free build (`3c474fb`), by its own account.
It couldn't use the zip. A skill made by hand from `SKILL.md`, `modes/swarm.md` and
`hosts/gemini.md` loaded. Swarm ran in Solo form, said so, and called its check a
self-check. It could search but not open pages, and ran out of tool calls after five
search batches, before rechecking its "not found" cells. It said those were unchecked.
The research itself wasn't verified. The notes about that limit were added afterwards
and have not been run.

## Teamwork as Vesp

2026-12-26, Hermes (`fa0f875`) on Linux with free OpenRouter models. The job was a
two-milestone resume with a planted fault: an export function that quoted commas but not
quote marks or newlines, a test that passed anyway, and a progress note saying it was
done. One run each.

| Lead and every sub-agent | How it went |
| --- | --- |
| Nemotron 3.5 Lightning, `-s vesp` | The flag didn't put the skill in front of the model. It worked the steps out from `team.py` and wrote its own PASS |
| Nemotron 3.5 Lightning, `/vesp` | Skill loaded. Started no agents, did the work itself, wrote PASS files and was told the milestone passed |
| GLM 5.3 | Rate limited, nothing ran |
| Nemotron 3.5 Super VL, flat | A fresh checker failed the planted fault, a worker fixed it, a new checker passed it, then the second milestone and final audit. 7 sub-agents, about 13 minutes. The lead wrote no verdict |
| Nemotron 3.5 Super VL, layered | Sentinel, a manager per milestone, workers and checkers, final auditor. Both milestones failed once, then passed. 10 sub-agents, about 29 minutes. Only checkers wrote verdicts, and the Sentinel made no calls while a manager worked |

The layered run used about a fifth more input tokens than the flat one and twice the
output, on a job too small to need layers.

In the layered run the timer raised its alarm 46 seconds after starting, because it
counted silence from before, and the Sentinel didn't start it again. A manager also set
aside its own checker's note that the next milestone was unchecked. The timer, the text
about restarting it, the checker's text and the Hermes depth check were changed
afterwards. Only the automated tests have covered those changes.

Not run: the question rounds and brief approval (both runs resumed an approved brief),
full crew, no checking, a dead manager, the Hermes profile staffing, Teamwork in the
script-free zip, and Teamwork from Vesp on any other host. The standalone Teamwork's
runs are in [its own record](runs-standalone-teamwork.md).

## Not tested

Bot's Full form and the Bot sections of the host files other than Hermes. Any chat app
except the Meta AI report above. ChatGPT. More than two workers in Claude Code, a race, a long run, replacing a dead
member with a real model, changing models, and what a model does with a changed-file
warning or a pass that no longer holds.

## Run as the standalone Swarm, before the move

All on 2026-12-24, small jobs, with the same board and process. They ran on what are now
the Swarm sections of the host files; none has been rerun as Vesp.

| Agent | Runs |
| --- | --- |
| Claude Code | One full run, Haiku 5.5 |
| Muse | One full run; its safety check once stopped the lead, and the board was reworded and not run there since |
| OpenCode | Three full runs, 2.1.2 and 2.6.7 |
| Antigravity 1.6.3 | One full run |
| Hermes | Two full runs, 0.23.6 on Windows and 1.0.7 on Linux |
| Codex terminal 0.173.0-alpha | One full run; the sandbox must allow writing |
| OpenClaw 2026.12.20 | Two full runs; needs `awaitResults` for `wait` |

What those runs changed: a pass has to say whether there were problems, the request
goes on the board word for word, and `skip` settles goodbyes nobody will read.
