"""Run with python -m unittest discover -s tests. No external packages."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "engineering-template" / "ai-native-engineering"


class Starter(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.project = Path(scratch.name) / "New Project"
        self.docs = self.project / "docs"
        self.ledger = self.docs / "README.md"
        self.scripts = self.project / "scripts"

    def command(self, script, *args, ok=True):
        run = subprocess.run([sys.executable, "-X", "utf8", script, *args],
                             capture_output=True, encoding="utf-8")
        self.assertEqual(run.returncode == 0, ok, run.stderr or run.stdout)
        return run

    def init(self, *flags, ok=True):
        return self.command(SKILL / "scripts/init.py", self.project, *flags, ok=ok)

    def new(self, name, ok=True):
        return self.command(self.scripts / "new_spec.py", name, "Example", ok=ok)

    def test_preview_and_preservation(self):
        self.init("--dry-run")
        self.assertFalse(self.project.exists())
        (self.project / ".git").mkdir(parents=True)
        for name in ("README.md", "LICENSE", ".gitignore", ".git/config"):
            (self.project / name).write_bytes(b"preserve")
        self.init()
        self.assertFalse(list(self.project.rglob("SKILL.md")))
        self.assertEqual([p.name for p in (self.project / ".codex/agents").iterdir()], ["qa.toml"])
        self.assertNotIn("model =", (self.project / ".codex/config.toml").read_text(encoding="utf-8"))
        before = {p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()}
        self.init(ok=False)
        self.assertEqual(before, {p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()})
        for name in ("README.md", "LICENSE", ".gitignore", ".git/config"):
            self.assertEqual((self.project / name).read_bytes(), b"preserve")

    def test_collision_before_any_write(self):
        self.project.mkdir()
        (self.project / "AGENTS.md").write_text("custom", encoding="utf-8")
        self.init(ok=False)
        self.assertEqual([p.name for p in self.project.iterdir()], ["AGENTS.md"])

    def test_numbering_and_reformatted_english(self):
        self.init("--lang", "en")
        self.new("create")
        text = self.ledger.read_text(encoding="utf-8")
        self.ledger.write_text(text.replace("| ID |", "|  ID  |").replace("---", " --- "), encoding="utf-8")
        self.new("003-pick")
        self.new("003-conflict", ok=False)
        tmp = self.docs / ".ledger-004-filter.tmp"
        tmp.write_bytes(b"keep")
        self.new("filter")
        self.assertEqual(tmp.read_bytes(), b"keep")
        self.assertIn("004-filter/spec.md) | Draft", self.ledger.read_text(encoding="utf-8"))
        self.assertEqual(len(list((self.docs / "specs").glob("*/*.md"))), 12)

    def test_failed_index_replace_leaves_no_untracked_iteration(self):
        self.init()
        before = self.ledger.read_bytes()
        script = self.scripts / "new_spec.py"
        with patch.object(sys, "argv", [str(script), "save", "Save"]), \
             patch.object(Path, "replace", side_effect=PermissionError("locked")), \
             patch("sys.stderr"), self.assertRaises(SystemExit):
            runpy.run_path(str(script), run_name="__main__")
        self.assertEqual(self.ledger.read_bytes(), before)
        self.assertFalse((self.docs / "specs/001-save").exists())
        self.assertFalse(list(self.docs.glob(".ledger-*")))

    def test_latest_evidence_and_missing_task(self):
        self.init()
        self.new("create")
        folder = self.docs / "specs/001-create"
        check = self.scripts / "check_spec.py"
        self.command(check, "001", "--ready", ok=False)
        for file, content in {
            "spec": "| AC-01 | 输入标题 | 显示新任务 |",
            "plan": "验证写入后可见",
            "tasks": "| 已完成 | T01 | — | 表单 | AC-01 |",
        }.items():
            (folder / (file + ".md")).write_text(content, encoding="utf-8")
        self.command(check, "001")
        record = folder / "acceptance.md"
        for result, ok in [("通过",False), ("PASS",False), ("PASS · saved",True),
                           ("失败 · 重复",False), ("通过 · 只出现一条记录",True)]:
            with record.open("a", encoding="utf-8") as log:
                log.write(f"\n| run | AC-01 | 真实 | {result} | list count |\n")
            self.command(check, "001", "--ready", ok=ok)
        (folder / "tasks.md").write_text("", encoding="utf-8")
        self.command(check, "001", "--ready", ok=False)

    def test_guide_is_current(self):
        build = runpy.run_path(str(ROOT / "site/build_cases.py"))["build"]
        self.assertEqual(build(), (ROOT / "site/cases.js").read_text(encoding="utf-8"))
        self.assertEqual(len(json.loads(build().split(" = ", 1)[1].rstrip(";\n"))["zh"]), 12)
