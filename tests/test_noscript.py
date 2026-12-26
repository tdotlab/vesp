"""The script-free build has to come from the skill, whole, with nothing that runs."""
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILL = REPO / "skills/vesp"
BUILD = REPO / "tools/noscript.py"


class NoScript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.zip"
            subprocess.run([sys.executable, str(BUILD), str(out)], check=True, capture_output=True)
            with zipfile.ZipFile(out) as z:
                cls.files = {n: z.read(n).decode("utf-8") for n in z.namelist()}

    def test_only_the_skill_text_is_in_it(self):
        source = {p.relative_to(SKILL).as_posix() for p in SKILL.rglob("*.md")}
        self.assertEqual(set(self.files), source)  # SKILL.md at the top, nothing that runs

    def test_it_says_there_is_no_board_and_drops_the_full_form(self):
        self.assertIn("This copy has no scripts", self.files["SKILL.md"])
        swarm = self.files["modes/swarm.md"]
        for gone in ("## Start", "## Keep it moving", "## Finish", "BOARD"):
            self.assertNotIn(gone, swarm)
        for kept in ("## Split it well", "## Limits", "## Relay", "## Solo", '"not found"'):
            self.assertIn(kept, swarm)

    def test_teamwork_does_the_gate_script_by_hand(self):
        mode = self.files["modes/teamwork.md"]
        self.assertNotIn("scripts/team.py", mode)
        self.assertNotIn("--checks", mode)
        for kept in ("There is none in this copy", "## 3. Plan", "## 4. Run each milestone", "## Relay", "## Solo"):
            self.assertIn(kept, mode)

    def test_everything_else_is_copied_as_it_is(self):
        for name, text in self.files.items():
            if name not in ("SKILL.md", "modes/swarm.md", "modes/teamwork.md"):
                self.assertEqual(text, (SKILL / name).read_text(encoding="utf-8"), name)


if __name__ == "__main__":
    unittest.main()
