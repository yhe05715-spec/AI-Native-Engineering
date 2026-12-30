"""Refresh the offline case reader from the example documents. Python 3.9+."""
import html
import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent
SPECS = SITE.parent / "examples/TaskBoard/docs/specs"
SUMMARIES = {
    "001-create": [
        "A user can add a task and find it after a restart. AC-01 trims the title, AC-02 rejects whitespace, and AC-03 checks persistence after refresh and restart.",
        "The HTML form posts JSON to /tasks. Python validates the title before storing it in SQLite. The server returns 201, then the client reloads the list. Invalid requests return 400 without writing.",
        "T01 connects the form to POST /tasks. T02 rejects blank input in both layers. T03 checks that a saved record survives a server restart.",
        "Local checks passed for AC-01 through AC-03. Demo appeared without surrounding spaces, blank input returned 400, and the stored record survived a restart. No public deployment was tested."],
    "002-search": [
        "AC-04 adds case-insensitive filtering by title. Ignore surrounding spaces and restore the full list when the query is cleared.",
        "Keep the complete collection in memory and filter a copy on input. This avoids another API call and assumes the entire list is available locally.",
        "T01 adds a filter input, an empty-result state and a way to restore all tasks. No database or API change is needed.",
        "AC-04 passed locally. The query dEMo matched Demo, zzz produced no matches, and clearing the field restored Report and Demo."],
    "003-sort": [
        "AC-05 lets users choose newest or oldest first. Reloading restores the default. AC-06 keeps the search term when sorting and the selected order when clearing the filter.",
        "Filter the in-memory collection before sorting a copy by increasing or decreasing ID. Do not persist the selection or change the API. Revisit ID ordering if historical imports become possible.",
        "T01 implements the order selector for AC-05. T02 depends on T01 and keeps both controls independent for AC-06. Both tasks are complete.",
        "QA used Edge with a local HTTP service and a temporary SQLite database. AC-05 passed. A2/B/A1 became A1/B/A2, then reset on reload. AC-06 passed. Filtering on A yielded A2/A1, changing order yielded A1/A2, clearing yielded A1/B/A2. Lead accepted the local change. Production and concurrent writes were outside scope."]
}


def render(text):
    # Only the heading, paragraph, pipe table and diagram subset used by TaskBoard.
    result = []
    for part in text.strip().split("\n\n"):
        block = html.escape(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", part))
        if block.startswith("|"):
            rows = []
            for idx, line in enumerate(block.splitlines()):
                if idx == 1:
                    continue
                tag = "th" if idx == 0 else "td"
                cells = "".join(f"<{tag}>{cell.strip()}</{tag}>" for cell in line.strip("|").split("|"))
                rows.append(f"<tr>{cells}</tr>")
            result.append("<table>" + "".join(rows) + "</table>")
        elif part.startswith("```mermaid"):
            result.append("<p>" + " → ".join(map(html.escape, re.findall(r"\[([^\]]+)\]", part))) + "</p>")
        elif block.startswith("# "):
            result.append(f"<h2>{block[2:]}</h2>")
        elif block.startswith("## "):
            result.append(f"<h3>{block[3:]}</h3>")
        elif not part.startswith("["):
            result.append(f"<p>{block}</p>")
    return "".join(result)


def build():
    pages = {"zh": {}, "en": {}}
    for name, summaries in SUMMARIES.items():
        for file, text in zip(("spec", "plan", "tasks", "acceptance"), summaries):
            path = f"{name}/{file}.md"
            pages["zh"][path] = render((SPECS / path).read_text(encoding="utf-8"))
            pages["en"][path] = render(f"# {name} · {file.title()}\n\n{text}")
    return "const casePages = " + json.dumps(pages, ensure_ascii=False, indent=2) + ";\n"


if __name__ == "__main__":
    (SITE / "cases.js").write_text(build(), encoding="utf-8")
