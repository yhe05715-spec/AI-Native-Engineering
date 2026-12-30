"""Create a numbered four-document iteration and register it in docs/README.md."""
import argparse
from pathlib import Path
import re
from tempfile import NamedTemporaryFile

DOCS = Path(__file__).resolve().parents[1] / "docs"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("key", help="create or 001-create")
    parser.add_argument("title", help="User outcome / 用户目标")
    args = parser.parse_args()
    index = DOCS / "README.md"
    ledger = index.read_text(encoding="utf-8")
    en = bool(re.search(r"(?mi)^\|\s*ID\s*\|", ledger))
    key, title = args.key, args.title.strip()
    specs = DOCS / "specs"
    used = {int(n) for n in re.findall(r"(?m)^\|\s*([0-9]+)\s*\|", ledger)}
    used.update(int(p.name.split("-")[0]) for p in specs.iterdir()
                if re.match(r"^[0-9]+-", p.name))
    if re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", key):
        key = f"{max(used, default=0)+1:03}-{key}"
    if not re.fullmatch(r"[0-9]{3,}-[a-z0-9]+(?:-[a-z0-9]+)*", key):
        parser.error("Use an ID such as 001-create" if en else "目录名示例 001-create")
    if not title or any(c in title for c in "|[]\r\n<>"):
        parser.error("Use a single plain-text title" if en else "请使用单行纯文本标题")
    number = key.partition("-")[0]
    if int(number) in used or int(number) == 0:
        parser.error("ID already exists. Resume it or choose another." if en else "该编号已存在，请接续已有迭代或改用新编号")
    headers = re.findall(r"(?m)^\|(?:[ \t]*:?-{3,}:?[ \t]*\|){5}[ \t]*$", ledger)
    if len(headers) != 1:
        parser.error("Check the ledger header. No files written." if en else "请核对需求台账表头，未写入文件")
    header = headers[0]
    template = (specs / "_template.md").read_text(encoding="utf-8")
    parts = re.split(r"\n## (?=(?:spec|plan|tasks|acceptance)\.md · )", template)[1:]
    pages = {}
    for section in parts:
        heading, body = section.split("\n", 1)
        name, label = heading.split(" · ", 1)
        pages[name] = f"# {number} {label} · {title}\n\n{body.strip()}\n"
    if set(pages) != {"spec.md", "plan.md", "tasks.md", "acceptance.md"}:
        parser.error("Missing template sections. Check _template.md" if en else "模板缺少标准四文件，请核对 _template.md")
    dest = specs / key
    base = "specs/" + key
    row = (f"| {number} | [{title}]({base}/spec.md) | 草稿 | 待确认 | "
           f"[方案]({base}/plan.md) · [任务]({base}/tasks.md) · [验收]({base}/acceptance.md) |")
    if en:
        row = (f"| {number} | [{title}]({base}/spec.md) | Draft | TBD | "
               f"[Plan]({base}/plan.md) · [Tasks]({base}/tasks.md) · [Acceptance]({base}/acceptance.md) |")
    created = []
    made_folder = False
    pending = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=DOCS,
                                prefix=".ledger-", delete=False) as out:
            pending = Path(out.name)
            out.write(ledger.replace(header, header + "\n" + row, 1))
        dest.mkdir()
        made_folder = True
        for name, text in pages.items():
            path = dest / name
            with path.open("x", encoding="utf-8") as output:
                created.append(path)
                output.write(text)
        if index.read_text(encoding="utf-8") != ledger:
            raise OSError("Ledger changed during creation / 台账已变化，请重试")
        pending.replace(index)
    except OSError as error:
        for path in created:
            path.unlink(missing_ok=True)
        if made_folder and not any(dest.iterdir()):
            dest.rmdir()
        parser.error(str(error))
    finally:
        if pending is not None:
            pending.unlink(missing_ok=True)
    print(dest)


if __name__ == "__main__":
    main()
