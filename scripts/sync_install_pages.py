#!/usr/bin/env python3
"""Keep each skill's "copy-paste install" page in sync with the real skill files.

The skill files under .agents/skills/<skill>/ are the single source of truth.
This script regenerates the student-facing copy-paste block inside a dedicated
install page for each skill, so the two never drift apart.

Current mapping:
    .agents/skills/lesson-design/          ->  skills/lesson-design.skill.md
    .agents/skills/startup-advisor-eduhk/  ->  skills/startup-advisor-eduhk.skill.md
    .agents/skills/mr-socrates/            ->  skills/mr-socrates.skill.md
    .agents/skills/test-gen/               ->  skills/test-gen.skill.md
    .agents/skills/big-buddha/             ->  skills/big-buddha.skill.md
    .agents/skills/yangming-bot/           ->  skills/yangming-bot.skill.md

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
#   dir    : the skill folder containing SKILL.md
#   page   : the skills/ page whose block to regenerate
#   opener : the line telling the AI what to say when it first asks the user
SKILLS = {
    "lesson-design": {
        "dir": ROOT / ".agents" / "skills" / "lesson-design",
        "page": ROOT / "skills" / "lesson-design.skill.md",
        "opener": 'then act as a lesson designer and first ask me:\n"What topic would you like to design a lesson for?"',
    },
    "startup-advisor-eduhk": {
        "dir": ROOT / ".agents" / "skills" / "startup-advisor-eduhk",
        "page": ROOT / "skills" / "startup-advisor-eduhk.skill.md",
        "opener": 'then act as a startup advisor and first ask me:\n"What is your business idea?"',
    },
    "mr-socrates": {
        "dir": ROOT / ".agents" / "skills" / "mr-socrates",
        "page": ROOT / "skills" / "mr-socrates.skill.md",
        "opener": 'then act as a Socratic professor and first ask me:\n"What do you want to learn today?"',
    },
    "test-gen": {
        "dir": ROOT / ".agents" / "skills" / "test-gen",
        "page": ROOT / "skills" / "test-gen.skill.md",
        "opener": 'then act as a test generator and first ask me:\n"What are the intended learning outcomes for your test?"',
    },
    "big-buddha": {
        "dir": ROOT / ".agents" / "skills" / "big-buddha",
        "page": ROOT / "skills" / "big-buddha.skill.md",
        "opener": 'then act as the Buddha and first ask me:\n"有什么想不通的，请跟我说。"',
    },
    "yangming-bot": {
        "dir": ROOT / ".agents" / "skills" / "yangming-bot",
        "page": ROOT / "skills" / "yangming-bot.skill.md",
        "opener": 'then act as Wang Yangming and first ask me:\n"有什么想不通的，请跟我说。"',
    },
}


def _markers(skill: str) -> tuple[str, str]:
    return (
        f"<!-- SKILL:{skill}:START -->",
        f"<!-- SKILL:{skill}:END -->",
    )


def _skill_files(skill_dir: pathlib.Path) -> list[str]:
    """Return the skill's files as relative paths, SKILL.md first."""
    files = []
    for p in sorted(skill_dir.rglob("*")):
        if p.is_file() and p.name != ".DS_Store":
            files.append(p.relative_to(skill_dir).as_posix())
    files.sort(key=lambda f: (f != "SKILL.md", f))
    return files


def build_header(skill: str) -> str:
    cfg = SKILLS[skill]
    files = _skill_files(cfg["dir"])

    numbered = "\n".join(
        f"{i}. Filename {name}" for i, name in enumerate(files, start=1)
    )

    plural = (len(files) != 1)
    noun = "files" if plural else "file"
    save = "Save them" if plural else "Save it"

    return (
        "Please install the following skill and start using it right away.\n"
        "\n"
        f"[What to do] Save the {noun} below exactly as written:\n"
        f"{numbered}\n"
        f"{save} into your global (user-level) skills directory so it is available\n"
        f"in every project — for example, ~/.agents/skills/{skill}/ (Codex,\n"
        f"Cursor, OpenCode, Antigravity), ~/.claude/skills/{skill}/ (Claude Code),\n"
        f"or ~/.workbuddy/skills/{skill}/ (WorkBuddy).\n"
        f"To keep it to one project only instead, save under that project's\n"
        f".agents/skills/{skill}/ folder.\n"
        "If you cannot write files, memorise and strictly follow all the rules in\n"
        "\"SKILL.md\" below instead — the effect is the same.\n"
        "\n"
        f'When done, reply "Ready", {cfg["opener"]}\n'
        "\n"
    )


def build_block(skill: str) -> str:
    cfg = SKILLS[skill]
    files = _skill_files(cfg["dir"])

    lines = [
        "```text",
        build_header(skill).rstrip("\n"),
    ]
    for name in files:
        content = (cfg["dir"] / name).read_text(encoding="utf-8").rstrip("\n")
        lines += [
            f"========== File {name} ==========",
            "",
            content,
            "",
        ]
    lines += [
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
        _update_page(cfg["page"], skill, build_block(skill))


if __name__ == "__main__":
    main()
