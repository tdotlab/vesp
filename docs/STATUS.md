# Status

Updated 2026-12-26. Step 1 of the merge: Swarm is in, with a router and reduced
forms. Teamwork, Bot and Orchestrator haven't moved.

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

The board has 40 automated tests.

## Not tested

The Meta AI app or any other chat app. Vesp on any host except Claude Code. More than
two workers, a race, a long run, replacing a dead member with a real model, picking up
a run in a new session, changing models, and what a model does with a changed-file
warning or a pass that no longer holds.

## Run as the standalone Swarm, before the move

All on 2026-12-24, small jobs, with the same board and process. These show the host
notes work; none has been rerun as Vesp.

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
