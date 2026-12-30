"""Create a numbered four-document iteration and register it in docs/README.md."""
import argparse
from pathlib import Path
import re

DOCS = Path(__file__).resolve().parents[1] / "docs"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("key", help="001-create")
    parser.add_argument("title", help="用户可见的目标")
    args = parser.parse_args()
    index = DOCS / "README.md"
    ledger = index.read_text(encoding="utf-8")
    en = "| ID |" in ledger
    key, title = args.key, args.title.strip()
    if not re.fullmatch(r"[0-9]{3,}-[a-z0-9]+(?:-[a-z0-9]+)*", key):
        parser.error("Use an ID such as 001-create" if en else "目录名示例 001-create")
    if not title or any(c in title for c in "|[]\r\n<>"):
        parser.error("Use a single plain-text title" if en else "请使用单行纯文本标题")
    number = key.partition("-")[0]
    specs = DOCS / "specs"
    if any(specs.glob(number + "-*")) or re.search(r"(?m)^\|\s*" + number + r"\s*\|", ledger):
        parser.error("ID already exists. Resume it or choose another." if en else "该编号已存在，请接续已有迭代或改用新编号")
    headers = re.findall(r"(?m)^\|(?:[ \t]*:?-{3,}:?[ \t]*\|){5}[ \t]*$", ledger)
    if len(headers) != 1:
        parser.error("Check the ledger header. No files written." if en else "请核对需求台账表头，未写入文件")
    header = headers[0]
    template = (specs / "_template.md").read_text(encoding="utf-8")
    parts = template.split("\n## ")[1:]
    pages = {}
    for section in parts:
        heading, body = section.split("\n", 1)
        name, label = heading.split(" · ", 1)
        pages[name] = f"# {number} {label} · {title}\n\n{body.strip()}\n"
    if set(pages) != {"spec.md", "plan.md", "tasks.md", "acceptance.md"}:
        parser.error("Missing template sections. Check _template.md" if en else "模板缺少标准四文件，请核对 _template.md")
    dest = specs / key
    dest.mkdir()
    for name, text in pages.items():
        (dest / name).write_text(text, encoding="utf-8")
    base = "specs/" + key
    row = (f"| {number} | [{title}]({base}/spec.md) | 草稿 | 待确认 | "
           f"[方案]({base}/plan.md) · [任务]({base}/tasks.md) · [验收]({base}/acceptance.md) |")
    if en:
        row = (f"| {number} | [{title}]({base}/spec.md) | Draft | TBD | "
               f"[Plan]({base}/plan.md) · [Tasks]({base}/tasks.md) · [Acceptance]({base}/acceptance.md) |")
    index.write_text(ledger.replace(header, header + "\n" + row, 1), encoding="utf-8")
    print(dest)


if __name__ == "__main__":
    main()
