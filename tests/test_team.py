"""python -m unittest discover tests   (no models, no network)"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills/vesp/scripts/team.py"
BRIEF = "Goal\n\n- R1: add() adds. Check: python -m unittest\n- R2: sub() subtracts. Check: python -m unittest\n"
PLAN = "# Plan\n\n## M1 add (R1)\n\n## M2 sub (R2)\n"
PASS = "PASS\nWrong: none\nNot checked: none\nTried: ran it\n"


class Run(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="team test "))  # the space is deliberate
        self.addCleanup(shutil.rmtree, self.root, True)
        self.write("app.py", "def add(a, b):\n    return a + b\n")
        self.write(".teamwork/job/brief.md", BRIEF)

    def setup_run(self, *args):
        self.call(SCRIPT, "new", "job", "--project", str(self.root), *args)
        self.folder = self.root / ".teamwork/job"
        self.copy = self.folder / "team.py"
        self.write(".teamwork/job/plan.md", PLAN)

    def call(self, script, *args, code=0):
        r = subprocess.run([sys.executable, str(script), *args], capture_output=True, text=True, encoding="utf-8",
                           cwd=self.root, timeout=60)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        return r.stdout

    def t(self, *args, **k):
        return self.call(self.copy, *args, **k)

    def write(self, name, text):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def gate(self, milestone, *roles, verdict=None):
        out = self.paths(self.t("gate", milestone, *roles))
        if verdict is not None:
            for p in out:
                p.write_text(verdict, encoding="utf-8")
        return ["gates/" + p.name for p in out]

    def paths(self, printed):
        return [Path(line) for line in printed.splitlines() if line.endswith(".md")]

    def age(self, minutes):
        """Make every file look this old."""
        then = time.time() - minutes * 60
        for folder, _, names in os.walk(self.root):
            for n in names:
                os.utime(os.path.join(folder, n), (then, then))

    def watching_for(self, minutes, last_seen=0):
        """As if a watch had been running that long, and last looked that many minutes ago."""
        now = time.time()
        self.write(".teamwork/job/team.watch", json.dumps({"since": now - minutes * 60, "seen": now - last_seen * 60}))

    # ---- setting up

    def test_new_needs_an_approved_brief(self):
        (self.root / ".teamwork/job/brief.md").unlink()
        self.assertIn("get the user's yes", self.call(SCRIPT, "new", "job", "--project", str(self.root), code=1))

    def test_new_copies_itself_and_refuses_twice(self):
        self.setup_run()
        self.assertTrue(self.copy.exists())
        self.assertEqual((self.root / ".teamwork/.gitignore").read_text(), "*\n")
        self.assertIn("already set up", self.call(SCRIPT, "new", "job", "--project", str(self.root), code=1))

    # ---- gates

    def test_two_milestones_then_the_final_audit(self):
        self.setup_run()
        self.assertIn("Still needs a reviewer", self.t("check", "M1", code=1))
        self.gate("M1", "reviewer", verdict=PASS)
        self.assertIn("M1: PASSED", self.t("check", "M1"))
        self.write("app.py", "def add(a, b):\n    return a + b\n\ndef sub(a, b):\n    return a - b\n")
        self.gate("M2", "reviewer", verdict=PASS)
        out = self.t("check", code=1)  # M1 stays passed; only the final audit is left
        self.assertIn("M1: PASSED", out)
        self.assertIn("M2: PASSED", out)
        self.assertIn("final: NOT PASSED", out)
        self.gate("final", "auditor", verdict=PASS)
        self.assertIn("final: PASSED", self.t("check"))
        self.write("app.py", "broken\n")
        self.assertIn("final: NOT PASSED", self.t("check", code=1))
        self.assertIn("final: DID NOT PASS", self.t("finish"))

    def test_a_pass_nobody_recorded_dies_with_the_product(self):
        self.setup_run()
        self.gate("M1", "reviewer", verdict=PASS)
        self.write("app.py", "changed\n")
        out = self.t("check", "M1", code=1)
        self.assertIn("doesn't count", out)
        self.assertIn("app.py", out)  # it names what moved

    def test_gating_again_reopens_a_milestone(self):
        self.setup_run()
        self.gate("M1", "reviewer", verdict=PASS)
        self.t("check", "M1")
        self.gate("M1", "reviewer", verdict="FAIL\nadd() is wrong for strings\n")
        self.assertIn("M1: NOT PASSED", self.t("check", "M1", code=1))

    def test_verdicts_that_must_not_pass(self):
        self.setup_run()
        for verdict in ("FAIL\nbroken\n",
                        "**Verdict: FAIL**\nbroken\n",
                        "PASS\nWrong: add() ignores b\nNot checked: none\n",
                        "PASS\nWrong:\n- add() ignores b\nNot checked: none\n",
                        "PASS\nWrong: none\nNot checked: the tests\n",
                        "PASS\nLooks good to me.\n",
                        "Looks good\nPASS\n",
                        ""):
            with self.subTest(verdict=verdict):
                self.gate("M1", "reviewer", verdict=verdict)
                self.assertIn("M1: NOT PASSED", self.t("check", "M1", code=1))
                self.write("app.py", f"# {time.time()}\n")  # so this verdict no longer counts

    def test_prose_starting_with_wrong_is_not_the_wrong_part(self):
        self.setup_run()
        self.gate("M1", "reviewer", verdict="PASS\nWrong inputs are rejected, I tried.\n**Wrong:** none.\n**Not checked:** nothing\n")
        self.assertIn("M1: PASSED", self.t("check", "M1"))

    def test_a_fail_is_not_outvoted(self):
        self.setup_run()
        self.gate("M1", "reviewer", verdict="FAIL\nbroken\n")
        self.gate("M1", "reviewer", verdict=PASS)
        self.assertIn("Blocked by", self.t("check", "M1", code=1))

    def test_followup_closes_what_was_not_checked(self):
        self.setup_run()
        first = self.gate("M1", "reviewer", verdict="PASS\nWrong: none\nNot checked: the tests\n")[0]
        self.assertIn("names what it closes", self.t("gate", "M1", "followup", code=1))
        second = str(self.paths(self.t("gate", "M1", "followup", "--covers", first))[0])
        Path(second).write_text("PASS\nWrong: none\nNot checked: one test\n", encoding="utf-8")
        third = str(self.paths(self.t("gate", "M1", "followup", "--covers", "gates/" + Path(second).name))[0])
        Path(third).write_text(PASS, encoding="utf-8")
        self.assertIn("M1: PASSED", self.t("check", "M1"))

    def test_setting_a_finding_aside(self):
        self.setup_run()
        file = self.gate("M1", "reviewer")[0]
        self.assertIn("hasn't been written", self.t("accept", file, "I say so", code=1))
        self.write(f".teamwork/job/{file}", "FAIL\nadd(1, 2) returns 4\n")
        self.t("accept", file, "python -c 'print(add(1, 2))' printed 3")
        self.assertIn("M1: PASSED", self.t("check", "M1"))
        self.assertIn(f"Set aside {file}", self.t("finish"))

    def test_full_crew_then_one_reviewer_after_a_fix(self):
        self.setup_run("--checks", "full")
        self.gate("M1", "reviewer", verdict=PASS)
        self.assertIn("a critic", self.t("check", "M1", code=1))  # one checker is not the crew
        critic, challenger, auditor = self.gate("M1", "critic", "challenger", "auditor", verdict=PASS)
        self.write(f".teamwork/job/{critic}", "FAIL\nbroken\n")
        self.t("check", "M1", code=1)
        self.write("app.py", "def add(a, b):\n    return b + a\n")
        self.gate("M1", "reviewer", verdict=PASS)
        self.assertIn("M1: PASSED", self.t("check", "M1"))

    def test_checks_none_is_reported_unchecked(self):
        self.setup_run("--checks", "none")
        self.assertIn("unchecked", self.t("gate", "M1", "reviewer", code=1))
        out = self.t("check")
        self.assertIn("M1: UNCHECKED", out)
        self.assertNotIn("PASSED", out)
        self.assertIn("Nobody checked this", self.t("finish"))

    def test_paperwork(self):
        self.setup_run("--estimate", "2")
        self.write(".teamwork/job/brief.md", BRIEF.replace("adds", "multiplies"))
        self.write(".teamwork/job/plan.md", "## M1 add (R1)\n")
        for n in range(4):
            self.t("log", f"started worker: {n}")
        out = self.t("check", code=1)
        for want in ("differs from the approved copy", "no longer covers R2", "4 agents started"):
            self.assertIn(want, out)
        self.t("approve", "the user asked for multiply")
        self.assertNotIn("differs", self.t("check", code=1))

    def test_checkers_started_together_are_all_recorded(self):
        self.setup_run()
        with ThreadPoolExecutor(6) as pool:
            names = list(pool.map(lambda _: self.paths(self.t("gate", "M1", "reviewer"))[0], range(6)))
        self.assertEqual(len(set(names)), 6)
        self.assertEqual(self.t("check", "M1", code=1).count("not written"), 6)

    # ---- the timer

    def test_watch_once(self):
        self.setup_run()
        self.assertIn("Still moving", self.t("watch", "--once"))
        self.age(90)
        self.assertIn("QUIET", self.t("watch", "--once", code=3))
        self.t("finish")
        self.assertIn("finished", self.t("watch", "--once"))

    def test_watch_sleeps_then_reports_quiet_once(self):
        self.setup_run("--every", "60")
        self.age(90)
        self.watching_for(90)
        self.assertIn("run \"watch\" again", self.t("watch", code=3))
        self.assertIn("Still moving", self.t("watch", "--max", "0.02"))  # the same silence isn't raised twice at once

    def test_silence_from_before_watching_does_not_count(self):
        self.setup_run("--every", "60")
        self.age(90)
        self.assertIn("Still moving", self.t("watch", "--max", "0.02"))
        self.watching_for(90, last_seen=30)  # an old watch, long gone
        self.assertIn("Still moving", self.t("watch", "--max", "0.02"))

    def test_watch_keeps_counting_when_the_host_cuts_it_off(self):
        self.setup_run("--every", "180")
        self.age(200)
        self.watching_for(170, last_seen=1)
        self.assertIn("Still moving", self.t("watch", "--max", "0.02"))
        self.watching_for(181, last_seen=1)
        self.assertIn("QUIET", self.t("watch", "--max", "0.02", code=3))

    def test_no_timer(self):
        self.setup_run("--every", "0")
        self.assertIn("no timer", self.t("watch", code=1))


if __name__ == "__main__":
    unittest.main()
