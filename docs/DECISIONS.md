# Decisions

**The job picks the mode, the host picks the form.** A host is judged by the tools it
really has, not by its name. No mode is refused because the host is weak; the one
hard limit is that a self-check is never called independent. (2026-12-26)

**One skill in one folder.** A chat app that takes a single upload gets everything,
and a run reads only the router, one mode and one host file. (2026-12-26)

**Built from the standalone repos, with their history.** A ChatGPT-made bundle of the
four was looked at and not copied. The two board bugs it had fixed were fixed again
here, with tests. (2026-12-26)

**A worker is told it passed only if that still holds.** The board compares the files
with what was checked, and looks at every verifier's verdict, before saying so.
(2026-12-26)

**Run folders are still `.swarm/`.** Renaming them buys nothing yet. (2026-12-26)
