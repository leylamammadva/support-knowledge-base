import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import lint_kb  # noqa: E402

GOOD = """---
id: KB-001
title: Example
applies_to: Anything
status: Published
last_reviewed: 2026-12-10
related: []
---

# KB-001 Example

## Symptom
x

## Environment
x

## Cause
x

## Resolution
1. Do it.

## Verify
x

## Escalate when
x
"""


def write(directory, name, text):
    (directory / name).write_text(text, encoding="utf-8")


def test_repository_knowledge_base_is_clean():
    assert lint_kb.lint(index_path=ROOT / "README.md") == []


def test_good_article_passes(tmp_path):
    write(tmp_path, "KB-001-example.md", GOOD)
    assert lint_kb.lint(tmp_path) == []


def test_missing_section_is_reported(tmp_path):
    write(tmp_path, "KB-001-example.md", GOOD.replace("## Verify\nx\n\n", ""))
    assert any("missing section '## Verify'" in p for p in lint_kb.lint(tmp_path))


def test_bad_status_and_date_are_reported(tmp_path):
    bad = GOOD.replace("Published", "Done").replace("2026-12-10", "10.12.2026")
    write(tmp_path, "KB-001-example.md", bad)
    problems = lint_kb.lint(tmp_path)
    assert any("status must be" in p for p in problems)
    assert any("last_reviewed" in p for p in problems)


def test_broken_related_link_is_reported(tmp_path):
    write(tmp_path, "KB-001-example.md", GOOD.replace("related: []", "related: [KB-999]"))
    assert any("KB-999 does not exist" in p for p in lint_kb.lint(tmp_path))


def test_file_name_must_match_id(tmp_path):
    write(tmp_path, "KB-002-example.md", GOOD)
    assert any("does not start with its id" in p for p in lint_kb.lint(tmp_path))


def test_resolution_must_be_numbered(tmp_path):
    write(tmp_path, "KB-001-example.md", GOOD.replace("1. Do it.", "Do it."))
    assert any("numbered list" in p for p in lint_kb.lint(tmp_path))
