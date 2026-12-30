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
        before = {p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()}
        self.init(ok=False)
        self.assertEqual(before, {p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()})
        for name in ("README.md", "LICENSE", ".gitignore", ".git/config"):
            self.assertEqual((self.project / name).read_bytes(), b"preserve")

    def test_bilingual_default_team_and_models_alias(self):
        presets = {
            "config.toml": ("gpt-6.3-astra", "high"),
            "agents/developer.toml": ("gpt-6.2-sol", "high"),
            "agents/qa.toml": ("gpt-6.2-sol", "medium"),
        }
        for language in ("zh", "en"):
            with self.subTest(language=language):
                self.project = self.project.parent / language
                preview = self.init("--lang", language, "--dry-run")
                self.assertFalse(self.project.exists())
                self.init("--lang", language)
                project_files = {path.relative_to(self.project).as_posix()
                                 for path in self.project.rglob("*") if path.is_file()}
                self.assertEqual(set(preview.stdout.splitlines()[1:]), project_files)
                self.assertEqual({path for path in project_files if path.startswith(".codex/")},
                                 {f".codex/{path}" for path in presets})
                config = self.project / ".codex"
                for path, (model, effort) in presets.items():
                    body = (config / path).read_text(encoding="utf-8")
                    self.assertIn(f'model = "{model}"', body.splitlines())
                    self.assertIn(f'model_reasoning_effort = "{effort}"', body.splitlines())
                main_config = (config / "config.toml").read_text(encoding="utf-8")
                self.assertRegex(main_config, r"(?m)^\[agents\]$")
                self.assertRegex(main_config, r"(?m)^max_concurrent_threads_per_session = 2$")
                self.assertRegex(main_config, r"(?m)^max_depth = 1$")
                for role in ("developer", "qa"):
                    body = (config / f"agents/{role}.toml").read_text(encoding="utf-8")
                    self.assertRegex(body, rf'(?m)^name = "{role}"$')
                    self.assertRegex(body, r"Do not[^.]*spawn agents")
                default_config = config
                self.project = self.project.with_name(f"{language} alias")
                self.init("--lang", language, "--models")
                for path in presets:
                    self.assertEqual((default_config / path).read_bytes(),
                                     (self.project / ".codex" / path).read_bytes())

    def test_inherit_models_keeps_team_and_conflicts_are_read_only(self):
        self.init("--models", "--inherit-models", ok=False)
        self.assertFalse(self.project.exists())
        self.init("--inherit-models")
        team = self.project / ".codex"
        for path in ("config.toml", "agents/developer.toml", "agents/qa.toml"):
            default = (SKILL / "assets/template/.codex" / path).read_text(encoding="utf-8")
            expected = "\n".join(line for line in default.split("\n")
                                 if not line.startswith(("model =", "model_reasoning_effort =")))
            self.assertEqual((team / path).read_text(encoding="utf-8"), expected.lstrip("\n"))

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
        for slug in ("001-create", "003-pick", "004-filter"):
            with self.subTest(slug=slug):
                folder = self.docs / "specs" / slug
                names = {"spec.md", "plan.md", "tasks.md", "acceptance.md"}
                self.assertEqual({page.name for page in folder.iterdir()}, names)
                for name in names:
                    self.assertEqual(self.ledger.read_text(encoding="utf-8").count(
                        f"(specs/{slug}/{name})"), 1)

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

    def test_bilingual_archive_failure_and_retest(self):
        cases = {
            "zh": ("未开始", "已完成", "通过", "失败", "未执行", "待补充"),
            "en": ("Open", "Done", "PASS", "FAIL", "Not run", "TBD"),
        }
        for language, (open_task, done, passed, failed, not_run, placeholder) in cases.items():
            with self.subTest(language=language):
                self.project = self.project.parent / language
                self.docs = self.project / "docs"
                self.ledger = self.docs / "README.md"
                self.scripts = self.project / "scripts"
                self.init("--lang", language)
                self.new("create")
                folder = self.docs / "specs/001-create"
                check = self.scripts / "check_spec.py"
                (folder / "spec.md").write_text("| AC-01 | Submit title | One row saved |\n", encoding="utf-8")
                (folder / "plan.md").write_text("Submit the title and count saved rows.\n", encoding="utf-8")
                tasks = folder / "tasks.md"
                tasks.write_text(f"| {done} | T01 | — | Form | AC-01 |\n", encoding="utf-8")
                ledger = self.ledger.read_text(encoding="utf-8")
                self.ledger.write_text(ledger.replace("001-create/plan.md)", "001-create/other.md)"),
                                       encoding="utf-8")
                self.assertIn("plan.md not linked", self.command(check, "001", ok=False).stderr)
                self.ledger.write_text(ledger, encoding="utf-8")
                self.command(check, "001-create")

                record = folder / "acceptance.md"
                batches = (
                    (f"{passed} · one row saved", "rows=1", None),
                    (f"{failed} · duplicate row saved", "rows=2", "needs PASS and observation"),
                    (not_run, "no retest was attempted", "incomplete evidence"),
                    (passed, "rows=1", "needs PASS and observation"),
                    (f"{passed} · {placeholder}", "rows=1", "needs PASS and observation"),
                    (f"{passed} · one row saved", f"**{placeholder}**", "incomplete evidence"),
                    (f"{passed} · one row saved", "rows=1", None),
                )
                history = record.read_text(encoding="utf-8")
                for batch, (result, evidence, error) in enumerate(batches, start=1):
                    with self.subTest(batch=batch):
                        row = f"| QA-{batch} | AC-01 | Fixture | {result} | {evidence} |\n"
                        with record.open("a", encoding="utf-8") as log:
                            log.write(row)
                        history += row
                        run = self.command(check, "001", "--ready", ok=error is None)
                        if error:
                            self.assertIn(error, run.stderr)
                        else:
                            self.assertIn("LeaderAgent review required", run.stdout)
                self.assertEqual(record.read_text(encoding="utf-8"), history)
                tasks.write_text(f"| {open_task} | T01 | — | Form | AC-01 |\n", encoding="utf-8")
                self.assertIn("T01 open", self.command(check, "001", "--ready", ok=False).stderr)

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
