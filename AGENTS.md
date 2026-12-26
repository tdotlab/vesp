# Vesp

- `README.md` covers purpose, install and limits. `docs/STATUS.md` says what has
  been tested, `docs/DECISIONS.md` why it is built this way.
- `skills/vesp/SKILL.md` is the router and `modes/` the processes. Both stay free of
  host-specific tool names. Those go in `hosts/`, one file per host: facts true in
  every mode at the top, then a `## <Mode>` section for what only that mode does. Say
  each fact once.
- Keep it short. A run reads the router, one mode and one host file, often on a small
  model, and pays for the other modes' sections in that file.
- Codex and Hermes notes point bots at the code block under "## The brief" in
  `modes/bot.md`. Keep that heading.
- A weak host gets a reduced form, never a refusal. A check of your own work is never
  called independent.
- `tools/noscript.py` builds the copy without the board. In a mode file, what only the
  board can do goes under Start, Keep it moving or Finish, which it leaves out.
- `scripts/board.py` is the board. One file, standard library only, Python 3.9+,
  Windows, Linux and macOS. `new` copies it into each run, so it must work alone.
- Swarm mode is modelled on Antigravity's `/swarm`: starts at once, one open board,
  everyone sees everything. Teamwork's ideas (briefs to approve, milestones, hidden
  reports) belong in Teamwork mode.
- Never paste in text from Antigravity's built-in skills. Work from its public docs.
- `scripts/team.py` is Teamwork's gate script, under the same rules. It reads files and
  can't prove who wrote them; the README says so.
- After changing Teamwork's process, run it with a planted fault, on a small model.
- The board sees file contents, not who wrote them. Don't let it, or a doc, claim
  more. If what it can see changes, update "What the board can't see" in the README.
- The text the board prints is what steers the members. Keep it short: it is paid for
  on every run.
- Run `python -m unittest discover tests` after changing either script. Update
  `docs/STATUS.md` with what was really run, on which agent and model.
- This repo is public. Keep notes about anyone's machines or accounts out of it.
