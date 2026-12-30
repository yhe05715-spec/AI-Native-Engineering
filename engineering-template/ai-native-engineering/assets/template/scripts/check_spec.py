"""Check one iteration for missing traceability. Does not run tests or approve releases."""
import argparse
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
AC = re.compile(r"AC-[0-9]+")
TASK = re.compile(r"T[0-9]+")
EMPTY = {
    "", "n/a", "none", "tbd", "todo", "pending", "placeholder", "not run",
    "not tested", "blocked", "skipped", "待填写", "待确认", "待补充", "待验证",
    "未执行", "未运行", "未测试", "阻塞", "跳过", "不适用",
}
PASS = re.compile(r"^(?:通过|PASS)[ ·。,.，:：–—-]+(.+)$", re.IGNORECASE)
UNTESTED = re.compile(r"\b(?:tbd|not run|not tested)\b|待填写|未执行|未运行|未测试",
                      re.IGNORECASE)


def rows(text):
    """Read simple pipe tables as used in the four-file template."""
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("|"):
            cells = line[1:].removesuffix("|")
            yield [value.strip() for value in re.split(r"(?<!\\)\|", cells)]


def missing(value):
    return value.strip(" \t·。,.，:：–—-*_\x60").casefold() in EMPTY


def check(folder, ledger, ready):
    errors = []
    pages = {}
    for name in ("spec", "plan", "tasks", "acceptance"):
        page = folder / (name + ".md")
        if not page.is_file():
            errors.append(f"{page.name} missing / 缺失")
            continue
        pages[name] = page.read_text(encoding="utf-8")
        if f"(specs/{folder.name}/{page.name})" not in ledger:
            errors.append(f"{page.name} not linked / 台账未链接")
    if len(pages) != 4:
        return errors
    criteria, linked, tasks, latest = set(), set(), set(), {}
    for row in rows(pages["spec"]):
        if not AC.fullmatch(row[0]):
            continue
        key = row[0]
        if key in criteria or len(row) != 3 or any(map(missing, row)):
            errors.append(f"spec.md {key} duplicate or incomplete / 重复或不完整")
        criteria.add(key)
    if not criteria:
        errors.append("spec.md missing AC / 没有验收编号")
    for row in rows(pages["tasks"]):
        if len(row) < 2 or not TASK.fullmatch(row[1]):
            continue
        key = row[1]
        ids = set(AC.findall(row[-1]))
        if key in tasks or len(row) != 5 or missing(row[3]) or not ids:
            errors.append(f"tasks.md {key} duplicate or incomplete / 重复或不完整")
        tasks.add(key)
        linked.update(ids)
        if ready and row[0].casefold() not in {"已完成", "完成", "done", "completed"}:
            errors.append(f"{key} open / 任务未完成")
    for row in rows(pages["acceptance"]):
        if len(row) > 1 and AC.fullmatch(row[1]):
            latest[row[1]] = row
    for key in sorted((linked | set(latest)) - criteria):
        errors.append(f"{key} not in spec.md / 未定义")
    for key in sorted(criteria):
        if key not in linked:
            errors.append(f"{key} missing task / 缺少任务")
        if key not in latest:
            errors.append(f"{key} missing record / 缺少验收行")
        elif ready:
            row = latest[key]
            if len(row) != 5 or any(map(missing, row)):
                errors.append(f"{key} incomplete evidence / 缺少实测证据")
            else:
                passed = PASS.fullmatch(row[3])
                if not passed or missing(passed[1]) or UNTESTED.search(passed[1]):
                    errors.append(f"{key} needs PASS and observation / 最新记录须通过并给出观察值")
    plan = pages["plan"]
    if not plan.strip() or "待填写" in plan or "TBD" in plan:
        errors.append("plan.md incomplete / 方案未补齐")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("iteration", help="001 or 001-create")
    parser.add_argument("--ready", action="store_true",
                        help="Check task closure and latest QA evidence fields")
    args = parser.parse_args()
    options = [f for f in (DOCS / "specs").iterdir() if f.is_dir()
               and args.iteration in (f.name, f.name.partition("-")[0])]
    if len(options) != 1:
        parser.error("Choose one iteration / 请指定唯一迭代")
    folder = options[0]
    problems = check(folder, (DOCS / "README.md").read_text(encoding="utf-8"), args.ready)
    if problems:
        parser.exit(1, "\n".join(problems) + "\n")
    checked = "evidence fields" if args.ready else "links"
    print(f"{folder.name} · {checked} OK · LeaderAgent review required / 待 LeaderAgent 终验")


if __name__ == "__main__":
    main()
