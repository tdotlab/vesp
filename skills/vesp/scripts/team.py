#!/usr/bin/env python3
"""Bookkeeping for Vesp's teamwork mode. One file, standard library only.

    python team.py new <name> --checks one      once the user has approved .teamwork/<name>/brief.md

That copies this file into the run folder. Every later command uses the copy:

    python .teamwork/<name>/team.py --help

The process is in modes/teamwork.md: read that first, not this file.

It does the Sentinel's paperwork: who was asked to check what, whether their verdicts
still count, and whether anything has moved lately. It reads files. It can't tell who
wrote them.
"""
import argparse
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKIP = {".git", ".swarm", ".teamwork", "node_modules", "__pycache__", ".venv", "venv", ".pytest_cache",
        ".mypy_cache", ".ruff_cache", "target", ".gradle", ".next"}
MAX_FILES = 20000
NAME = re.compile(r"[a-z][a-z0-9-]{0,39}$")
FULL = ("critic", "challenger", "auditor")
ROLES = ("reviewer", "followup") + FULL


class Refused(Exception):
    pass


# ---- files -----------------------------------------------------------------

def product_files(root):
    """The project's files, without the run folders. None if there are too many to compare."""
    names = None
    if (root / ".git").exists():
        try:
            out = subprocess.run(["git", "-C", str(root), "ls-files", "-z", "-co", "--exclude-standard"],
                                 capture_output=True, check=True, timeout=60).stdout
            names = [n for n in out.decode("utf-8", "replace").split("\0") if n and not SKIP & set(n.split("/")[:-1])]
        except (OSError, subprocess.SubprocessError):
            pass
    if names is None:
        names = []
        for folder, dirs, found in os.walk(root):
            dirs[:] = [d for d in dirs if d not in SKIP]
            names += [(Path(folder) / n).relative_to(root).as_posix() for n in found]
            if len(names) > MAX_FILES:
                return None
    return sorted(names) if len(names) <= MAX_FILES else None


def snapshot(root):
    """{path: hash of its contents}, so a pass stops counting when the product changes."""
    names = product_files(root)
    if names is None:
        return None
    out = {}
    for n in names:
        try:
            out[n] = hashlib.sha256((root / n).read_bytes()).hexdigest()[:16]
        except FileNotFoundError:
            continue  # tracked but deleted
        except OSError:
            out[n] = "unreadable"
    return out


def print_of(files):
    return "too-big" if files is None else hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()[:16]


def read(path):
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return ""


# ---- the run ---------------------------------------------------------------

def load():
    for _ in range(5):  # Windows can refuse a read while the file is being replaced
        try:
            return json.loads(read(HERE / "team.json"))
        except ValueError:
            time.sleep(0.1)
    raise Refused('No run here. Use the copy in .teamwork/<name>/, or make one with "new".')


def save(run):
    tmp = HERE / "team.json.tmp"
    tmp.write_text(json.dumps(run, indent=1), encoding="utf-8")
    for _ in range(50):
        try:
            return os.replace(tmp, HERE / "team.json")
        except PermissionError:
            time.sleep(0.1)
    os.replace(tmp, HERE / "team.json")


def locked(fn):
    """One writer at a time: checkers are started in parallel."""
    def run_locked(a):
        lock = HERE / "team.lock"
        end = time.time() + 30
        while True:
            try:
                os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
                break
            except OSError:
                if time.time() > end:
                    raise Refused(f"Another command holds {lock}. If none is running, delete it.")
                time.sleep(0.1)
        try:
            return fn(a)
        finally:
            lock.unlink()
    return run_locked


def note(line):
    line = " ".join(line.split())
    with open(HERE / "log.md", "a", encoding="utf-8") as f:
        f.write(f"- {time.strftime('%m-%d %H:%M')} {line}\n")


def command():
    exe = Path(sys.executable).as_posix()
    script = (HERE / "team.py").as_posix()
    return f"{exe if ' ' not in exe else 'python'} " + (f'"{script}"' if " " in script else script)


# ---- verdicts --------------------------------------------------------------

HEAD = r"^[ \t#*>-]*"
FORM = """Write your verdict to your file in exactly this form, as plain lines (no tables):
PASS or FAIL, alone on the first line
Wrong: what is wrong, or only the word none
Not checked: what you couldn't check, or only the word none
Notes: anything else, including what you tried and what held up"""


def section(text, name):
    """What a verdict says under "Wrong" or "Not checked". "" for none, None if it has no such part."""
    m = re.search(HEAD + name + r"\b[ \t*]*(:[ \t*]*|$)", text, re.M | re.I)
    if not m:
        return None
    rest = text[m.end():]
    stop = re.search(HEAD + r"(Wrong|Not checked|Notes|Tried|Evidence)\b[ \t*]*(:|$)|^#", rest, re.M | re.I)
    body = rest[:stop.start()] if stop else rest
    body = " ".join(re.sub(HEAD, "", line).strip() for line in body.strip().splitlines()).strip()
    return "" if re.fullmatch(r"(?i)(none|nothing)[.!]?", body) else body or None


def judge(path):
    """(state, detail) for one verdict file, before looking at whether the product moved."""
    text = read(path)
    if not text.strip():
        return "missing", "not written. Only the checker you start writes it"
    first = text.strip().splitlines()[0].strip(" \t#*`")
    if re.search(r"\bFAIL\b", first):
        return "fail", "FAIL"
    if first != "PASS":
        return "bad", 'the first line must be "PASS" or "FAIL" alone'
    wrong, unchecked = section(text, "Wrong"), section(text, "Not checked")
    if wrong is None or unchecked is None:
        return "bad", 'a PASS needs a "Wrong:" part and a "Not checked:" part, each saying "none" or what'
    if wrong:
        return "fail", f"says PASS but lists something wrong: {wrong[:200]}"
    if unchecked:
        return "gaps", f"not checked: {unchecked[:200]}"
    return "clean", "PASS"


def milestones():
    return list(dict.fromkeys(re.findall(r"^#{1,6}\s*(M\d+)\b", read(HERE / "plan.md"), re.M)))


def evaluate(run, milestone, now):
    """(passed, lines to print) for one milestone, or "final"."""
    rows = [g for g in run["gates"] if g["milestone"] == milestone]
    accepted = run["accepted"]
    states = {}
    for g in rows:
        state, detail = judge(HERE / g["file"])
        if g["print"] != now:
            state, detail = "old", "doesn't count, because the product changed after this check started" + changed(g["print"], run)
        elif g["file"] in accepted:
            state, detail = "clean", f"set aside: {accepted[g['file']]}"
        states[g["file"]] = (state, detail)
    for g in reversed(rows):  # a clean follow-up closes what another checker couldn't check
        for f in g.get("covers") or []:
            if states.get(f, ("",))[0] == "gaps" and states[g["file"]][0] == "clean":
                states[f] = ("clean", f"what it didn't check is covered by {g['file']}")

    lines = [f"  {f}: {detail}" for f, (state, detail) in states.items()]
    clean = {g["role"] for g in rows if states[g["file"]][0] == "clean"}
    blocking = [f for f, (state, _) in states.items() if state in ("fail", "gaps")]
    if milestone == "final":
        need = [] if "auditor" in clean else ["a final auditor"]
    elif run["checks"] == "one":
        need = [] if "reviewer" in clean else ["a reviewer"]
    else:
        # The full crew goes first. After that a fix needs only one checker doing all three jobs.
        had_crew = all(any(g["role"] == r and judge(HERE / g["file"])[0] not in ("missing", "bad") for g in rows) for r in FULL)
        need = [] if had_crew and "reviewer" in clean else [f"a {r}" for r in FULL if r not in clean]
    if need:
        lines.append("  Still needs " + ", ".join(need) + " on the product as it is now.")
    if blocking:
        lines.append("  Blocked by " + ", ".join(blocking) + ". A fail gets fixed. \"Not checked\" gets a follow-up on just that.")
    return not need and not blocking, lines


def changed(before, run):
    """Which files moved since a check started, so stray test output is easy to spot."""
    try:
        old = json.loads(read(HERE / "scratch" / f"files-{before}.json"))
    except ValueError:
        return ""
    new = snapshot(Path(run["root"])) or {}
    names = sorted(n for n in set(old) | set(new) if old.get(n) != new.get(n))
    return f" ({', '.join(names[:4])}{' and more' if len(names) > 4 else ''})" if names else ""


def paperwork(run):
    """Things that are wrong whatever the verdicts say."""
    out = []
    brief, approved = read(HERE / "brief.md"), read(HERE / "scratch" / "brief-approved.md")
    if brief != approved:
        out.append('brief.md differs from the approved copy. If the user agreed to the change, run: approve "what changed"')
    plan = read(HERE / "plan.md")
    if plan:
        lost = [r for r in dict.fromkeys(re.findall(r"\bR\d+\b", approved)) if not re.search(rf"\b{r}\b", plan)]
        if lost:
            out.append(f"plan.md no longer covers {', '.join(lost)}.")
    started = len(re.findall(r"^- \S+ \S+ started\b", read(HERE / "log.md"), re.M | re.I))
    if run["estimate"] and started > 1.5 * run["estimate"]:
        out.append(f"{started} agents started against an estimate of {run['estimate']}. Ask the user before going on.")
    return out


def state_of_run(run):
    """One entry per milestone and for the final audit: (name, passed, lines). Records new passes."""
    now = print_of(snapshot(Path(run["root"])))
    names = list(dict.fromkeys(milestones() + [g["milestone"] for g in run["gates"] if g["milestone"] != "final"]))
    several = len(names) > 1  # with one milestone, its own gate is the final audit
    if several:
        names.append("final")
    rows = []
    for n in names:
        # A milestone that passed stays passed while later ones change the product. The final audit
        # has to run on the product as it ends up.
        if several and n != "final" and run["passed"].get(n) not in (None, now):
            rows.append((n, True, ["  Passed before later changes. Only the final audit covers those."]))
            continue
        passed, lines = evaluate(run, n, now)
        if passed and n != "final":
            run["passed"][n] = now
        rows.append((n, passed, lines))
    return rows


# ---- commands --------------------------------------------------------------

def cmd_new(a):
    global HERE
    if not NAME.match(a.name):
        raise Refused("Use a short lowercase name, like csv-export.")
    root = Path(a.project).resolve()
    run_dir = root / ".teamwork" / a.name
    if (run_dir / "team.json").exists():
        raise Refused(f"{run_dir} is already set up. Carry on with it.")
    if not read(run_dir / "brief.md").strip():
        raise Refused(f"Write the brief to {run_dir / 'brief.md'} and get the user's yes first.")
    for d in ("gates", "work", "scratch"):
        (run_dir / d).mkdir(exist_ok=True)
    ignore = root / ".teamwork" / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*\n", encoding="utf-8")
    shutil.copyfile(__file__, run_dir / "team.py")
    shutil.copyfile(run_dir / "brief.md", run_dir / "scratch" / "brief-approved.md")
    HERE = run_dir
    guide = Path(__file__).resolve().parent.parent / "modes" / "teamwork.md"
    save({"root": str(root), "checks": a.checks, "every": a.every, "estimate": a.estimate, "status": "running",
          "guide": guide.as_posix(), "gates": [], "accepted": {}, "passed": {}})
    note(f"run set up: checks {a.checks}, timer {a.every or 'off'}" + (" minutes" if a.every else ""))
    print(f"Ready. From now on use:\n  {command()} <command>\nThe user can watch with:\n  {command()} show --follow")


@locked
def cmd_gate(a):
    run = load()
    if run["checks"] == "none":
        raise Refused("The user chose no checkers. Report the work as unchecked.")
    if a.milestone != "final" and not re.fullmatch(r"M\d+", a.milestone):
        raise Refused('Name the milestone M1, M2 and so on, or "final".')
    if a.milestone == "final" and a.roles != ["auditor"]:
        raise Refused('The final audit is: gate final auditor')
    for r in a.roles:
        if r not in ROLES:
            raise Refused(f"No such checker: {r}. Use {', '.join(ROLES)}.")
    covers = [c.replace("\\", "/") for c in a.covers or []]
    for c in covers:
        if c not in [g["file"] for g in run["gates"]]:
            raise Refused(f"No verdict file {c} has been asked for.")
    if ("followup" in a.roles) != bool(covers):
        raise Refused('A follow-up names what it closes: gate M1 followup --covers gates/<file>.md')
    files = snapshot(Path(run["root"]))
    now = print_of(files)
    (HERE / "scratch" / f"files-{now}.json").write_text(json.dumps(files or {}), encoding="utf-8")
    run["passed"].pop(a.milestone, None)  # asking for a new check reopens it
    used = {g["file"] for g in run["gates"]}
    for role in a.roles:
        while True:
            tag = "".join(random.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(4))
            file = f"gates/{a.milestone}-{role}-{tag}.md"  # no round number: the checker sees the name
            if file not in used:
                break
        run["gates"].append({"milestone": a.milestone, "role": role, "file": file, "print": now,
                             "covers": covers if role == "followup" else []})
        note(f"started {role} for {a.milestone}: {file}")
        print((HERE / file).as_posix())
    save(run)
    print("Nothing is checked yet. Start a new agent for each path, with that checker's text from teamwork-roles.md.\n"
          "The agent writes the file. A verdict you write yourself is a faked check.\n"
          "End each checker's task with this, word for word, or its verdict may not count:\n" + FORM)


@locked
def cmd_check(a):
    run = load()
    problems = paperwork(run)
    rows = state_of_run(run)
    if run["checks"] != "none":
        save(run)
    if a.milestone:
        rows = [r for r in rows if r[0] == a.milestone]
        if not rows:
            raise Refused(f"No milestone {a.milestone}. plan.md names them in headings, like \"## M1\".")
    if not rows:
        problems.append('No milestones yet. plan.md names them in headings, like "## M1".')
    ok = not problems
    print(f"How this run works: {run['guide']} (read it before acting, if you haven't)")
    for p in problems:
        print(f"PROBLEM: {p}")
    for name, passed, lines in rows:
        if run["checks"] == "none":
            print(f"{name}: UNCHECKED, the user chose no checkers")
            continue
        ok = ok and passed
        print(f"{name}: {'PASSED' if passed else 'NOT PASSED'}")
        print("\n".join(lines))
    if ok and run["checks"] != "none":
        print("Read those verdicts before you say so: a PASS that describes wrong behaviour anywhere is a FAIL.")
    sys.exit(0 if ok else 1)


@locked
def cmd_accept(a):
    run = load()
    file = a.file.replace("\\", "/")
    if file not in [g["file"] for g in run["gates"]]:
        raise Refused(f"No verdict file {file} has been asked for.")
    if judge(HERE / file)[0] == "missing":
        raise Refused("That verdict hasn't been written, so there is nothing to set aside.")
    if not a.why.strip():
        raise Refused("Say how you know: the command and output that disprove it, or that the user agreed.")
    run["accepted"][file] = " ".join(a.why.split())
    note(f"set aside {file}: {a.why}")
    save(run)
    print("Set aside. It will be listed for the user at the end.")


@locked
def cmd_approve(a):
    load()
    if not a.why.strip():
        raise Refused("Say what the user agreed to.")
    shutil.copyfile(HERE / "brief.md", HERE / "scratch" / "brief-approved.md")
    note(f"brief changed, user agreed: {a.why}")
    print("Saved as the approved brief.")


def cmd_log(a):
    load()
    if not a.line.strip():
        raise Refused("There is nothing to log.")
    note(a.line)


def cmd_show(a):
    seen = 0
    while True:
        lines = read(HERE / "log.md").splitlines()
        for line in lines[seen:]:
            print(line, flush=True)
        seen = len(lines)
        if not a.follow or load()["status"] == "done":
            return
        time.sleep(2)


def last_change(run):
    """When anything in the project or the run folder last changed, and what."""
    root = Path(run["root"])
    paths = [root / n for n in product_files(root) or []]
    paths += [Path(folder) / n for folder, _, names in os.walk(HERE) for n in names if not n.startswith("team.")]
    best = (0.0, "")
    for p in paths:
        try:
            when = p.stat().st_mtime
        except OSError:
            continue
        if when > best[0]:
            best = (when, p.name)
    return best


def cmd_watch(a):
    run = load()
    every = a.every or run["every"]
    if not every:
        raise Refused("The user chose no timer.")
    quiet = every * 60
    if a.once:  # for a scheduler: look now and leave
        when, what = last_change(run)
        idle = int((time.time() - when) / 60)
        if run["status"] != "done" and time.time() - when >= quiet:
            print(f"QUIET: nothing has changed for {idle} minutes (last: {what}). Check whether the manager is still running.")
            sys.exit(3)
        print("The run is finished." if run["status"] == "done" else f"Still moving: {what} changed {idle} minutes ago.")
        return
    end = time.time() + a.max * 60 if a.max else None
    # Silence counts from when watching began, not before. A watch started again soon after one was
    # cut off, or after its own alarm, is the same watch.
    memo = HERE / "team.watch"
    try:
        seen = json.loads(read(memo))
        since = seen["since"] if time.time() - seen["seen"] < 600 else time.time()
    except (ValueError, KeyError, TypeError):
        since = time.time()
    while True:
        if load()["status"] == "done":
            print("The run is finished.")
            return
        when, what = last_change(run)
        idle = time.time() - max(when, since)
        if idle >= quiet:
            since = time.time()
            print(f"QUIET: nothing in the project or the run folder has changed for {int(idle / 60)} minutes (last: {what}). "
                  'Check whether the manager is still running, then run "watch" again.')
            memo.write_text(json.dumps({"since": since, "seen": since}), encoding="utf-8")
            sys.exit(3)
        memo.write_text(json.dumps({"since": since, "seen": time.time()}), encoding="utf-8")
        if end and time.time() >= end:
            print(f'Still moving: {what} changed {int((time.time() - when) / 60)} minutes ago. Run "watch" again.')
            return
        pause = min(quiet - idle, 60 if quiet > 60 else 1)
        time.sleep(max(0.2, min(pause, end - time.time()) if end else pause))


@locked
def cmd_finish(a):
    run = load()
    print("Tell the user:")
    for p in paperwork(run):
        print(f"- {p}")
    if run["checks"] == "none":
        print("- Nobody checked this. The user chose no checkers.")
    else:
        rows = state_of_run(run)
        for name, passed, _ in rows:
            print(f"- {name}: {'passed its check' if passed else 'DID NOT PASS'}")
        if not rows:
            print("- No milestones are in plan.md, so nothing was checked.")
    for file, why in run["accepted"].items():
        print(f"- Set aside {file}: {why}")
    run["status"] = "done"
    save(run)
    note("run finished")


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description="Bookkeeping for a teamwork run.")
    sub = p.add_subparsers(dest="cmd", required=True, metavar="command")

    def cmd(name, fn, help):
        c = sub.add_parser(name, help=help)
        c.set_defaults(fn=fn)
        return c

    c = cmd("new", cmd_new, "set up .teamwork/<name>/, after the brief is approved")
    c.add_argument("name")
    c.add_argument("--project", default=".")
    c.add_argument("--checks", choices=["one", "full", "none"], default="one")
    c.add_argument("--every", type=int, default=60, help="timer in minutes; 0 for none (default 60)")
    c.add_argument("--estimate", type=int, default=0, help="sub-agents the brief expects")
    c = cmd("gate", cmd_gate, "get the verdict file for each checker you are about to start")
    c.add_argument("milestone")
    c.add_argument("roles", nargs="+")
    c.add_argument("--covers", action="append", help="follow-up: the verdict whose unchecked part it closes")
    c = cmd("check", cmd_check, "do the verdicts and the paperwork hold up?")
    c.add_argument("milestone", nargs="?")
    c = cmd("accept", cmd_accept, "set a verdict's finding aside, with the proof")
    c.add_argument("file")
    c.add_argument("why")
    cmd("approve", cmd_approve, "save brief.md as approved, after the user agreed a change").add_argument("why")
    cmd("log", cmd_log, "add a line to the log").add_argument("line")
    cmd("show", cmd_show, "print the log").add_argument("--follow", action="store_true")
    c = cmd("watch", cmd_watch, "sleep until nothing has changed for a whole interval")
    c.add_argument("--every", type=int, help="minutes, if not the run's own setting")
    c.add_argument("--max", type=float, help="return after this many minutes anyway, for hosts that cut commands off")
    c.add_argument("--once", action="store_true", help="don't sleep: say now whether it has been quiet that long")
    cmd("finish", cmd_finish, "close the run and list what to tell the user")
    a = p.parse_args()
    try:
        a.fn(a)
    except Refused as e:
        print(e)
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)


if __name__ == "__main__":
    main()
