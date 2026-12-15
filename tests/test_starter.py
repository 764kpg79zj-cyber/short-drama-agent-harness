"""Keep the first practice exercise and its documented diagnostics reproducible."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class StarterTest(unittest.TestCase):
    def test_first_scene_then_own_copy(self):
        with tempfile.TemporaryDirectory(prefix="第一场 ") as scratch:
            base = Path(scratch)
            starter = base / "my-story"
            shutil.copytree(ROOT / "starter", starter)

            def check(*args):
                return subprocess.run(
                    [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "drama.py"),
                     "check", "my-story", "--rules", "my-story/rules.json", *args],
                    cwd=base, capture_output=True, encoding="utf-8", timeout=30)

            first = check("--strict", "--out", "review-first")
            self.assertEqual(first.returncode, 0, first.stderr + first.stdout)
            self.assertIn("集纲 1 · 正文 1 · 1 场 · 6 句对白", first.stdout)
            source = starter / "script.md"
            clean = source.read_text(encoding="utf-8")
            self.assertEqual((base / "review-first" / "script.md").read_text(encoding="utf-8"), clean)
            source.write_text(clean.replace("阿云（停在门口）：", "阿云：", 1), encoding="utf-8")
            broken = check("--out", "my-delivery")
            self.assertEqual(broken.returncode, 1, broken.stderr + broken.stdout)
            self.assertRegex(broken.stdout, r"第1集第1场 L\d+ 需要 △ 动作 或 角色（表演）：台词")
            self.assertFalse((base / "my-delivery").exists())
            source.write_text(clean.replace("今晚还有谁来？", "妈，等谁呢？", 1), encoding="utf-8")
            fixed = check("--strict", "--out", "my-delivery")
            self.assertEqual(fixed.returncode, 0, fixed.stderr + fixed.stdout)
            self.assertIn("妈，等谁呢？", (base / "my-delivery" / "script.md").read_text(encoding="utf-8"))
