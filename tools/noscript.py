#!/usr/bin/env python3
"""Zip the skill without its scripts, for hosts that refuse them (Gemini Chat).

    python tools/noscript.py [out.zip]

Built from skills/vesp each time, so there is no second copy to keep up to date.
The board goes, and with it the parts of a mode that only the board can do.
"""
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL = REPO / "skills/vesp"
NOTE = """
**This copy has no board** (`scripts/board.py`), for hosts that refuse scripts. There
is no Full form: use Relay or Solo. Where a note mentions the board or its commands,
that part doesn't apply.
"""
SWARM_INTRO = """# Swarm mode

You are the lead of a swarm. You split the job, give each piece to a named member,
and report to the user. Members are sub-agents.

"""
BOARD_ONLY = ("## Start", "## Keep it moving", "## Finish")


def swarm(text):
    sections = ["## " + part for part in text.split("\n## ")[1:]]
    for name in BOARD_ONLY:
        if not any(s.startswith(name + "\n") for s in sections):
            raise SystemExit(f'modes/swarm.md has no "{name}" section any more. Update tools/noscript.py.')
    kept = [s.rstrip() + "\n" for s in sections if s.split("\n")[0] not in BOARD_ONLY]
    return SWARM_INTRO + "\n".join(kept)


def router(text):
    head, rest = text.split("\n# Vesp\n", 1)
    return f"{head}\n# Vesp\n{NOTE}{rest}"


def build(out):
    out.parent.mkdir(parents=True, exist_ok=True)
    change = {"SKILL.md": router, "modes/swarm.md": swarm}
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path in sorted(SKILL.rglob("*.md")):
            name = path.relative_to(SKILL).as_posix()
            z.writestr(name, change.get(name, str)(path.read_text(encoding="utf-8")))


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO / "dist/vesp-noscript.zip"
    build(out)
    print(f"Wrote {out}")
