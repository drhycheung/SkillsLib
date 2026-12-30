#!/usr/bin/env python3
"""Keep each skill's "copy-paste install" page in sync with the real skill files.

The skill files under .agents/skills/<skill>/ are the single source of truth.
This script regenerates the student-facing copy-paste block inside a dedicated
install page for each skill, so the two never drift apart.

Current mapping:
    .agents/skills/startup-advisor-eduhk/  ->  docs/startup-advisor-eduhk.md

Each page's generated block is delimited by HTML comment markers (invisible in
rendered Markdown):

    <!-- SKILL:<skill-name>:START -->
    ```text
    ...generated content...
    ```
    <!-- SKILL:<skill-name>:END -->

Usage:
    python3 scripts/sync_install_pages.py
"""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# skill name -> dict with:
#   dir  : the skill folder containing SKILL.md
#   page : the docs/ page whose block to regenerate
#   opener: one line telling the AI what to say when it first asks the user
SKILLS = {
    "startup-advisor-eduhk": {
        "dir": ROOT / ".agents" / "skills" / "startup-advisor-eduhk",
        "page": ROOT / "docs" / "startup-advisor-eduhk.md",
        "opener": 'then act as a startup advisor and first ask me:\n"What is your business idea?"',
    },
}


def _markers(skill: str) -> tuple[str, str]:
    return (
        f"<!-- SKILL:{skill}:START -->",
        f"<!-- SKILL:{skill}:END -->",
    )


def build_header(skill: str) -> str:
    return (
        "Please install the following skill and start using it right away.\n"
        "\n"
        "[What to do] Save the files below exactly as written:\n"
        "1. Filename SKILL.md (main file)\n"
        "2. Filename references/lean-canvas-template.md (template)\n"
        f"Save them into your skills directory — for example, WorkBuddy uses\n"
        f".workbuddy/skills/{skill}/, and OpenCode / Cursor / Antigravity use\n"
        f".agents/skills/{skill}/.\n"
        "If you cannot write files, memorise and strictly follow all the rules in\n"
        "\"SKILL.md\" below instead — the effect is the same.\n"
        "\n"
        f'When done, reply "Ready", {SKILLS[skill]["opener"]}\n'
        "\n"
    )


def build_block(skill: str, skill_dir: pathlib.Path) -> str:
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8").rstrip("\n")
    template_md = (skill_dir / "references" / "lean-canvas-template.md").read_text(encoding="utf-8").rstrip("\n")

    lines = [
        "```text",
        build_header(skill).rstrip("\n"),
        "========== File 1: SKILL.md ==========",
        "",
        skill_md,
        "",
        "========== File 2: references/lean-canvas-template.md ==========",
        "",
        template_md,
        "",
        "========== End ==========",
        "```",
    ]
    return "\n".join(lines)


def _update_page(page: pathlib.Path, skill: str, block: str) -> None:
    start, end = _markers(skill)
    text = page.read_text(encoding="utf-8")

    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), flags=re.DOTALL)
    if not pattern.search(text):
        raise SystemExit(
            f"Markers {start!r} / {end!r} not found in {page}. "
            "Add them around the copy-paste block first."
        )

    new_text, count = pattern.subn(start + "\n" + block + "\n" + end, text, count=1)
    if count != 1:
        raise SystemExit(f"Expected exactly one marker pair in {page}.")

    page.write_text(new_text, encoding="utf-8")
    print(f"Updated {page.name} ({skill}).")


def main() -> None:
    for skill, cfg in SKILLS.items():
        block = build_block(skill, cfg["dir"])
        _update_page(cfg["page"], skill, block)


if __name__ == "__main__":
    main()
