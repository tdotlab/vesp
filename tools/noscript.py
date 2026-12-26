#!/usr/bin/env python3
"""Zip the skill without its scripts, for hosts that refuse them (Gemini Chat).

    python tools/noscript.py [out.zip]

Built from skills/vesp each time, so there is no second copy to keep up to date.
The scripts go, and with them the parts of a mode that only a script can do.
"""
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL = REPO / "skills/vesp"
NOTE = """
**This copy has no scripts** (`board.py`, `team.py`), for hosts that refuse them. Swarm
and Teamwork have no Full form here: use Relay or Solo. Orchestrator and Bot need no
scripts. Where a note mentions the board or its commands, that part doesn't apply.
"""
SWARM_INTRO = """# Swarm mode

You are the lead of a swarm. You split the job, give each piece to a named member,
and report to the user. Members are sub-agents.

"""
BOARD_ONLY = ("## Start", "## Keep it moving", "## Finish")
GATE = "## The gate script"
BY_HAND = f"""{GATE}

There is none in this copy. Wherever a file says `TEAM`, do that job yourself: keep the
log, name a file for each verdict or take it in the checker's reply, count a verdict
only if nothing changed after the check started, and tell the user at the end what
passed, what didn't and what was set aside. A timer works only if the host can wake you:
look at whether the manager is still running.
"""


def swarm(text):
    sections = ["## " + part for part in text.split("\n## ")[1:]]
    for name in BOARD_ONLY:
        if not any(s.startswith(name + "\n") for s in sections):
            raise SystemExit(f'modes/swarm.md has no "{name}" section any more. Update tools/noscript.py.')
    kept = [s.rstrip() + "\n" for s in sections if s.split("\n")[0] not in BOARD_ONLY]
    return SWARM_INTRO + "\n".join(kept)


def teamwork(text):
    head, *parts = text.split("\n## ")
    sections = ["## " + part for part in parts]
    if not any(s.startswith(GATE + "\n") for s in sections):
        raise SystemExit(f'modes/teamwork.md has no "{GATE}" section any more. Update tools/noscript.py.')
    kept = [(BY_HAND if s.startswith(GATE + "\n") else s).rstrip() + "\n" for s in sections]
    return head.rstrip() + "\n\n" + "\n".join(kept)


def router(text):
    head, rest = text.split("\n# Vesp\n", 1)
    return f"{head}\n# Vesp\n{NOTE}{rest}"


def build(out):
    out.parent.mkdir(parents=True, exist_ok=True)
    change = {"SKILL.md": router, "modes/swarm.md": swarm, "modes/teamwork.md": teamwork}
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(SKILL.rglob("*.md")):
            name = path.relative_to(SKILL).as_posix()
            z.writestr(name, change.get(name, str)(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / "dist/vesp-noscript.zip"
    build(out)
    print(f"Wrote {out}")
