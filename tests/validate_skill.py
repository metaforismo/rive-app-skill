#!/usr/bin/env python3
"""Repository-level structural validation for the rive-app Codex skill."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "rive-app"
SKILL_MD = SKILL_DIR / "SKILL.md"
REFERENCES = SKILL_DIR / "references"


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    if not SKILL_MD.is_file():
        fail("skills/rive-app/SKILL.md is missing")

    text = SKILL_MD.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail("SKILL.md must start with YAML frontmatter")

    frontmatter = match.group(1)
    keys = [line.split(":", 1)[0].strip() for line in frontmatter.splitlines() if ":" in line]
    if keys != ["name", "description"]:
        fail(f"frontmatter keys must be name and description only, got {keys}")
    if "name: rive-app" not in frontmatter:
        fail("skill name must be rive-app")

    if len(text.splitlines()) >= 500:
        fail("SKILL.md must stay under 500 lines")

    repository_text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in ROOT.rglob("*.md")
    )
    if re.search(r"\bTODO\b|\[TODO", repository_text, re.IGNORECASE):
        fail("stale TODO placeholder found")

    references = sorted(REFERENCES.glob("*.md"))
    if len(references) < 6:
        fail("expected comprehensive focused references")
    for reference in references:
        relative_link = f"references/{reference.name}"
        if relative_link not in text:
            fail(f"SKILL.md does not route to {relative_link}")
        body = reference.read_text(encoding="utf-8")
        if not body.startswith("# "):
            fail(f"{reference.name} needs a top-level heading")
        if len(body.splitlines()) > 100 and "## Contents" not in body:
            fail(f"{reference.name} exceeds 100 lines without a contents section")

    metadata = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
    if "$rive-app" not in metadata:
        fail("agents/openai.yaml default_prompt must mention $rive-app")

    sources = (REFERENCES / "official-sources.md").read_text(encoding="utf-8")
    required_sources = [
        "https://rive.app/docs/llms.txt",
        "https://rive.app/docs/feature-support",
        "https://rive.app/docs/getting-started/best-practices",
        "https://rive.app/docs/editor/data-binding/overview",
        "https://rive.app/docs/scripting/getting-started",
        "https://rive.app/docs/runtimes/getting-started",
    ]
    for url in required_sources:
        if url not in sources:
            fail(f"official source missing: {url}")

    print(
        f"OK: rive-app skill validated "
        f"({len(text.splitlines())} core lines, {len(references)} references)"
    )


if __name__ == "__main__":
    main()
