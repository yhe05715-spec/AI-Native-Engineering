"""Generate an opt-in AI-Native-Starter workspace using only the standard library."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="New or empty project directory")
    parser.add_argument("--models", action="store_true", help="Use bundled Codex model IDs")
    parser.add_argument("--lang", choices=("zh", "en"), default="zh", help="Project language")
    args = parser.parse_args()
    en = args.lang == "en"
    target = args.target.resolve()
    name = target.name
    if not re.fullmatch(r"[\w-]+", name):
        parser.error("Use letters, digits, hyphens or underscores." if en else "项目名请使用字母、数字、中文、下划线或短横线。")
    if target.exists() and (not target.is_dir() or any(p.name != ".git" for p in target.iterdir())):
        parser.error("Choose a new or empty folder. No files written." if en else "目标非空或不是目录，未写入文件。请选择新目录。")

    files = {}
    base = ROOT.parent / "assets" / "template"
    for source in base.rglob("*"):
        if not source.is_file():
            continue
        path = source.relative_to(base).as_posix().replace("PROJECT", name).removesuffix(".in")
        translated = base.parent / "en" / source.relative_to(base)
        if en and translated.is_file():
            source = translated
        content = source.read_text(encoding="utf-8").replace("{{project}}", name)
        if path.endswith(".toml") and not args.models:
            content = re.sub(r'(?m)^model = .*\n', '', content)
        files[path] = content
    if "AGENTS.md" not in files:
        parser.error("Missing template assets." if en else "缺少 template 目录，请下载完整仓库。")
    target.mkdir(parents=True, exist_ok=True)
    for path, content in files.items():
        dest = target / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("x", encoding="utf-8", newline="\n") as output:
            output.write(content)
    print(f"Created {len(files)} files. Open {target} in Codex." if en else f"已生成 {len(files)} 个文件。用 Codex 打开 {target}，描述第一个用户场景。")


if __name__ == "__main__":
    main()
