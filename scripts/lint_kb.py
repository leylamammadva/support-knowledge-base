"""Lint the knowledge base.

Checks that every article follows the template, that ids are unique and match the
file name, that related links point to existing articles, and that the index
lists every article. Exit code 1 on any problem.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "articles"

REQUIRED_KEYS = ["id", "title", "applies_to", "status", "last_reviewed", "related"]
REQUIRED_SECTIONS = [
    "## Symptom", "## Environment", "## Cause",
    "## Resolution", "## Verify", "## Escalate when",
]
STATUSES = {"Draft", "Published", "Retired"}
ID_RE = re.compile(r"^KB-\d{3}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("missing front matter")
    meta = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta, match.group(2)


def parse_related(value: str) -> list[str]:
    inner = value.strip().strip("[]")
    return [item.strip() for item in inner.split(",") if item.strip()]


def lint(articles_dir: Path = ARTICLES, index_path: Path | None = None) -> list[str]:
    problems: list[str] = []
    found: dict[str, Path] = {}
    parsed: dict[str, dict[str, str]] = {}

    for path in sorted(articles_dir.glob("KB-*.md")):
        try:
            meta, body = parse(path)
        except ValueError as exc:
            problems.append(f"{path.name}: {exc}")
            continue

        for key in REQUIRED_KEYS:
            if key not in meta:
                problems.append(f"{path.name}: missing front matter key '{key}'")
        article_id = meta.get("id", "")
        if not ID_RE.match(article_id):
            problems.append(f"{path.name}: id '{article_id}' is not of the form KB-123")
        elif not path.name.startswith(article_id + "-"):
            problems.append(f"{path.name}: file name does not start with its id {article_id}")
        if article_id in found:
            problems.append(f"{path.name}: duplicate id {article_id}")
        found[article_id] = path
        parsed[article_id] = meta

        if meta.get("status") not in STATUSES:
            problems.append(f"{path.name}: status must be one of {sorted(STATUSES)}")
        if not DATE_RE.match(meta.get("last_reviewed", "")):
            problems.append(f"{path.name}: last_reviewed must be YYYY-MM-DD")
        if f"# {article_id} " not in body:
            problems.append(f"{path.name}: the H1 heading must start with the id")
        for section in REQUIRED_SECTIONS:
            if section not in body:
                problems.append(f"{path.name}: missing section '{section}'")
        if "## Resolution" in body:
            resolution = body.split("## Resolution", 1)[1].split("\n## ", 1)[0]
            if not re.search(r"^1\. ", resolution, re.MULTILINE):
                problems.append(f"{path.name}: Resolution must be a numbered list")

    for article_id, meta in parsed.items():
        for target in parse_related(meta.get("related", "[]")):
            if target not in found:
                problems.append(f"{found[article_id].name}: related article {target} does not exist")
            if target == article_id:
                problems.append(f"{found[article_id].name}: article lists itself as related")

    if index_path is not None and index_path.exists():
        index = index_path.read_text(encoding="utf-8")
        for article_id, path in found.items():
            if f"articles/{path.name}" not in index:
                problems.append(f"README index does not list {path.name}")

    return problems


def main() -> int:
    problems = lint(index_path=ROOT / "README.md")
    for problem in problems:
        print("ERROR:", problem)
    count = len(list(ARTICLES.glob("KB-*.md")))
    if problems:
        print(f"\n{len(problems)} problem(s) in {count} article(s).")
        return 1
    print(f"OK: {count} article(s) checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
