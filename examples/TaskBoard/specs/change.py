"""Version one capability at a time, using only the Python standard library."""
import argparse
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
HISTORY = ROOT / "changes"
CURRENT = ROOT / "current"
GATE = "[x] 新增验收与存量回归均已通过"


def read(path):
    return path.read_text(encoding="utf-8")


def revision(path):
    return sha256(read(path).encode()).hexdigest() if path.exists() else "initial"


def state(folder):
    for marker in ("accepted", "cancelled"):
        if (folder / marker).exists():
            return marker
    return "draft"


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="op", required=True)
    commands.add_parser("list")
    for op in ("new", "accept", "cancel"):
        command = commands.add_parser(op)
        command.add_argument("id")
        if op == "new":
            command.add_argument("capability")
        if op == "cancel":
            command.add_argument("reason")
    args = parser.parse_args()
    if args.op == "list":
        for path in sorted(HISTORY.glob("*/base")):
            print(state(path.parent), path.parent.name, read(path).split()[0])
        return

    if not re.fullmatch(r"[0-9]{3,}-[a-z0-9-]+", args.id):
        parser.error("使用 001-create 形式的变更编号")
    folder = HISTORY / args.id
    if args.op == "new":
        name = args.capability
        if not re.fullmatch("[a-z][a-z0-9-]*", name):
            parser.error("能力名使用小写字母开头及数字、短横线")
        if any(HISTORY.glob(args.id.split("-")[0] + "-*")):
            parser.error("编号已存在，请使用新编号")
        current = CURRENT / (name + ".md")
        folder.mkdir(parents=True)
        (folder / "base").write_text(name + " " + revision(current), encoding="utf-8")
        (folder / "next.md").write_text(read(current) if current.exists() else
            f"# {name}\n\n- AC-01 待填写可验证行为与测试方法\n", encoding="utf-8")
        (folder / "change.md").write_text(
            f"# {args.id}\n\n目标与增删改范围：待填写\n\n验证命令、结果与风险：待填写\n\n- [ ] {GATE[4:]}\n",
            encoding="utf-8")
    else:
        if not (folder / "base").is_file() or state(folder) != "draft":
            parser.error("仅能操作已有草稿")
        if args.op == "cancel":
            if not args.reason.strip():
                parser.error("请说明取消原因")
            (folder / "cancelled").write_text(args.reason, encoding="utf-8")
        else:
            name, base = read(folder / "base").split()
            if not re.fullmatch("[a-z][a-z0-9-]*", name):
                parser.error("无效的能力名")
            current = CURRENT / (name + ".md")
            proposal = read(folder / "next.md")
            log = read(folder / "change.md")
            if revision(current) != base:
                parser.error("现行规格已变更，请基于最新版另建变更并合并差异")
            if GATE not in log or "待填写" in log + proposal or not proposal.strip():
                parser.error("请补齐规格、验证结果并确认验收")
            if revision(folder / "next.md") == base:
                parser.error("规格无变化，无需更新基线")
            CURRENT.mkdir(exist_ok=True)
            temp = folder / "pending.tmp"
            temp.write_text(proposal, encoding="utf-8")
            temp.replace(current)
            (folder / "accepted").write_text(revision(current), encoding="utf-8")
    print(state(folder), folder)


if __name__ == "__main__":
    main()
