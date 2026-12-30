"""Install AI-Native-Starter project files. No external dependencies."""
import argparse
import re
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
# Only ship the public project files, even when a developer has run scripts locally.
FILES = (
    "AGENTS.md", "PROJECTFrontend/AGENTS.md", "PROJECTServer/AGENTS.md",
    ".codex/config.toml", ".codex/agents/qa.toml", "contracts/openapi.yaml",
    "docs/README.md", "docs/specs/_template.md",
    "scripts/new_spec.py", "scripts/check_spec.py",
)
METADATA = {".git", ".gitignore", ".gitattributes", "readme", "readme.md",
            "license", "license.md", "license.txt", ".editorconfig", ".ds_store"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--models", action="store_true", help="Opt in to preset Codex model IDs")
    parser.add_argument("--lang", choices=("zh", "en"), default="zh")
    parser.add_argument("--dry-run", action="store_true", help="List changes without writing files")
    args = parser.parse_args()
    en = args.lang == "en"
    target = args.target.resolve()
    name = target.name
    if not re.fullmatch(r"[\w-][\w .-]*", name) or name.endswith((" ", ".")):
        parser.error("Use a project folder name such as MyApp." if en else "请使用有效项目目录名，如 MyApp。")
    if target.exists():
        if not target.is_dir():
            parser.error("Target is a file." if en else "目标是文件。")
        conflicts = sorted(p.name for p in target.iterdir()
                           if p.name.lower() not in METADATA or
                           (p.name != ".git" and not p.is_file()))
        if conflicts:
            parser.error(("Existing project content, no files written: " if en else
                          "发现已有项目内容，未写入文件。请核对 ") + ", ".join(conflicts))
    changes = {}
    for item in FILES:
        source = ASSETS / "template" / item
        if en and item.endswith(".md"):
            source = ASSETS / "en" / item
        if not source.is_file():
            parser.error(f"Missing asset / 缺少模板 {item}")
        body = source.read_text(encoding="utf-8").replace("{{project}}", name)
        if item.endswith(".toml") and not args.models:
            body = re.sub(r"(?m)^model = .*\n", "", body)
        changes[item.replace("PROJECT", name)] = body
    if args.dry_run:
        print(target, *changes, sep="\n")
        return
    for item, body in changes.items():
        path = target / item
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="\n") as out:
            out.write(body)
    print(f"AI-Native-Starter · {target}")
    print("Ready. Describe one user outcome in Codex." if en else "已初始化。现在可以直接描述第一项用户需求。")


if __name__ == "__main__":
    main()
