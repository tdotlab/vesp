# Decisions

**The job picks the mode, the host picks the form.** A host is judged by the tools it
really has, not by its name. No mode is refused because the host is weak; the one
hard limit is that a self-check is never called independent. (2026-12-26)

**One skill in one folder.** A chat app that takes a single upload gets everything,
and a run reads only the router, one mode and one host file. (2026-12-26)

**One file per host, shared by all modes.** Swarm, Teamwork and Bot each had their own
notes on the same hosts, and they had drifted apart. A run now reads a few sections it
doesn't need, which is the price of correcting a fact in one place. Two contradictions
were settled. On Hermes, a background child in a messaging chat can still ask for
approval after the lead's turn ends
([Hermes docs](https://hermes-agent.nousresearch.com/docs/user-guide/features/delegation),
read 2026-12-26). On Muse, assume sub-agents see the conversation: a code word said only
in the chat was repeated by one on 2026-12-24, after an earlier check had said they
don't. (2026-12-26)

**Built from the standalone repos, with their history.** A ChatGPT-made bundle of the
four was looked at and not copied. The two board bugs it had fixed were fixed again
here, with tests. (2026-12-26)

**A worker is told it passed only if that still holds.** The board compares the files
with what was checked, and looks at every verifier's verdict, before saying so.
(2026-12-26)

**Run folders are still `.swarm/`.** Renaming them buys nothing yet. (2026-12-26)

**Research is checked through its reports.** A worker that owns no files can be given a
verdict. The verdict is tied to its latest post, so reporting more makes the pass stale.
A goodbye given with `leave` after the pass doesn't, because workers say one routinely;
`done` names it instead. The verifier is shown its reports whole, whoever they were sent
to. `done` lists findings nobody checked. Fingerprinting the sources was not tried: the
board can't know which ones a researcher read. A real run found the gap: every verdict on
read-only research was refused. (2026-12-26)

**The script-free copy is built, not kept.** `tools/noscript.py` zips the skill without
`board.py` and without the sections that need it. A second copy in the repo would drift.
The tests fail if one of those sections is renamed or a board command turns up outside
them. (2026-12-26)

**"Not found" is a rule for the checker, not something the board enforces.** The board
could only look for the words, and can't tell a search from a claim of one. (2026-12-26)

**Teamwork checks with one agent by default.** An audit of a real 22-agent run found
half the tool calls went to checkers. One fresh checker now does the critic's,
challenger's and auditor's jobs; the three-checker crew is a choice asked at the start,
off by default, and worth it mostly where tokens are free. After a fix, one checker
re-checks in either case. (2026-12-26)

**The Sentinel's timer asks only whether the team is moving.** Hourly by default. A
sleeping command costs nothing where its exit can wake the agent, so that comes first
and a scheduled wake second. It never judges quality; checkers do that. (2026-12-26)

**A script keeps the Sentinel's paperwork.** `team.py` names verdict files, knows what
they cover and whether the product has changed since, so the Sentinel reads verdicts and
not logs. It is a second script, not part of `board.py`, because teams share no board.
It can't prove who wrote anything, and the docs say so. (2026-12-26)

**No progress messages.** Each one costs a turn of the most expensive reader. The run
folder and `team.py show` carry progress. (2026-12-26)

**The any-model Hermes plugin is in `extras/`.** It changes Hermes itself, so it isn't
part of the skill; the Hermes notes use it when it is there. It moved from
tdotlab/teamwork so that repo can be retired. (2026-12-31)

**All four are in before the new two are tried.** The owner's call: integrate first, then
test and tweak. (2026-12-26)

**Orchestrator is a page of instructions, not the Python program.** What carries over is the
plan with stop conditions, the planner not touching files, review of the changes and not
the report, and a round limit. The program in tdotlab/orchestrator calls model APIs with
its own keys, which no skill can do, so it stayed there. (2026-12-26)

**The planner isn't handed the builder's test output.** Two planners (Hermes and Codex) had
the rule to run the checks and reported the builder's output instead. The implementer now
says only whether each check passed, and the final report gives each check a line that says
whether the planner ran it. No script: a planner can still write a false line, and only the
session's records show that. (2026-12-31)

**On Codex, name a model and an effort together or neither.** In Codex 0.180.0 a spawn that
names a model without an effort gets that model's default, even for the session's own model,
so a Luna builder dropped from max to medium. (2026-12-31)

**The Hermes picker plugin came along, in `extras/`.** It is how Orchestrator was first
wanted, it is self-contained, and it isn't part of the skill, so no other host pays for it.
(2026-12-26)

**Bot keeps its brief word for word.** Codex and Hermes allow only a short first message,
so their notes send a bot to the code block under "## The brief" in `modes/bot.md`. Where
agents can't be opened, Bot runs with hidden sub-agents and says so, rather than turning
into Swarm. When nobody named a mode, the router prefers one the host runs in full.
(2026-12-26)
