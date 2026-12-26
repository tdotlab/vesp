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
