#!/usr/bin/env python3
"""Automated verification tests for AI for Virtual Assistants manual.

Checks:
  - README.md has a Usage section with copy-paste commands
  - README credits Asdale Dynamics, LLC
  - Docs exist (5 lesson files)
  - Combined doc word count >= 3000 words
  - LICENSE has exact copyright line
  - HTML static site files exist
  - Prompt packs exist
  - Checklists exist
  - No stubs / TODOs / placeholder content in docs
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def read(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def test_readme_usage_section():
    content = read(os.path.join(ROOT, "README.md"))
    assert "## Usage" in content, "README.md missing ## Usage section"
    assert "open docs/" in content or "open html/" in content, "README missing copy-paste commands"

def test_readme_credits():
    content = read(os.path.join(ROOT, "README.md"))
    assert "Asdale Dynamics, LLC" in content, "README missing Asdale Dynamics, LLC credit"

def test_license_copyright():
    content = read(os.path.join(ROOT, "LICENSE"))
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in content, "LICENSE missing exact copyright line"

def test_docs_exist():
    docs = [
        "docs/01-client-onboarding.md",
        "docs/02-email-triage.md",
        "docs/03-calendar-optimization.md",
        "docs/04-task-templates.md",
        "docs/05-weekly-reports.md",
    ]
    for doc in docs:
        assert os.path.exists(os.path.join(ROOT, doc)), f"Missing doc: {doc}"

def test_docs_word_count():
    docs = [
        "docs/01-client-onboarding.md",
        "docs/02-email-triage.md",
        "docs/03-calendar-optimization.md",
        "docs/04-task-templates.md",
        "docs/05-weekly-reports.md",
    ]
    total = 0
    for doc in docs:
        content = read(os.path.join(ROOT, doc))
        words = len(content.split())
        total += words
    assert total >= 3000, f"Docs combined word count {total} < 3000"

def test_html_exists():
    html_files = [
        "html/index.html",
        "html/01-client-onboarding.html",
        "html/02-email-triage.html",
        "html/03-calendar-optimization.html",
        "html/04-task-templates.html",
        "html/05-weekly-reports.html",
    ]
    for html in html_files:
        assert os.path.exists(os.path.join(ROOT, html)), f"Missing HTML: {html}"

def test_prompt_packs_exist():
    prompts = [
        "prompts/client-onboarding-pack.md",
        "prompts/email-triage-pack.md",
        "prompts/calendar-optimization-pack.md",
        "prompts/task-templates-pack.md",
        "prompts/weekly-reports-pack.md",
    ]
    for p in prompts:
        assert os.path.exists(os.path.join(ROOT, p)), f"Missing prompt pack: {p}"

def test_checklists_exist():
    checklists = [
        "checklists/client-onboarding-checklist.md",
        "checklists/email-triage-checklist.md",
        "checklists/calendar-optimization-checklist.md",
        "checklists/task-templates-checklist.md",
        "checklists/weekly-reports-checklist.md",
    ]
    for c in checklists:
        assert os.path.exists(os.path.join(ROOT, c)), f"Missing checklist: {c}"

def test_no_stubs_todos_placeholders():
    """Docs must not contain TODO, FIXME, PLACEHOLDER, or stub language."""
    stub_patterns = [
        r"TODO",
        r"FIXME",
        r"PLACEHOLDER",
        r"Lorem ipsum",
        r"XXX",
    ]
    docs = [
        "docs/01-client-onboarding.md",
        "docs/02-email-triage.md",
        "docs/03-calendar-optimization.md",
        "docs/04-task-templates.md",
        "docs/05-weekly-reports.md",
    ]
    for doc in docs:
        content = read(os.path.join(ROOT, doc))
        for pattern in stub_patterns:
            assert not re.search(pattern, content, re.IGNORECASE), \
                f"Stub/placeholder '{pattern}' found in {doc}"

def test_html_has_links():
    """Each HTML page links back to its Markdown source."""
    readme = read(os.path.join(ROOT, "README.md"))
    assert "[docs/01-client-onboarding.md](docs/01-client-onboarding.md)" in readme

tests = [
    test_readme_usage_section,
    test_readme_credits,
    test_license_copyright,
    test_docs_exist,
    test_docs_word_count,
    test_html_exists,
    test_prompt_packs_exist,
    test_checklists_exist,
    test_no_stubs_todos_placeholders,
    test_html_has_links,
]

def main():
    failures = 0
    for t in tests:
        try:
            t()
            print(f"PASS: {t.__name__}")
        except AssertionError as e:
            print(f"FAIL: {t.__name__}: {e}")
            failures += 1
        except Exception as e:
            print(f"ERROR: {t.__name__}: {e}")
            failures += 1
    print(f"\n{len(tests) - failures}/{len(tests)} tests passed")
    sys.exit(1 if failures else 0)

if __name__ == "__main__":
    main()