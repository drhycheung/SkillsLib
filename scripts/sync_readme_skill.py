#!/usr/bin/env python3
"""Keep the copy-paste skill block in README.md in sync with the real skill files.

The skill files under .agents/skills/startup-advisor-eduhk/ are the single source
of truth. This script regenerates the student-facing "copy and paste" block inside
README.md so the two never drift apart.

The block is delimited in README.md by these markers (HTML comments are invisible
in rendered Markdown):

    <!-- SKILL:startup-advisor-eduhk:START -->
    ```text
    ...generated content...
    ```
    <!-- SKILL:startup-advisor-eduhk:END -->

Usage:
    python3 scripts/sync_readme_skill.py
"""

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
SKILL_DIR = ROOT / ".agents" / "skills" / "startup-advisor-eduhk"
SKILL_MD = SKILL_DIR / "SKILL.md"
TEMPLATE_MD = SKILL_DIR / "references" / "lean-canvas-template.md"

START = "<!-- SKILL:startup-advisor-eduhk:START -->"
END = "<!-- SKILL:startup-advisor-eduhk:END -->"

HEADER = (
    "请帮我安装下面这个技能，并马上开始使用。\n"
    "\n"
    "【这一步请你做】把下面两个文件原样保存成文件：\n"
    "1. 文件名 SKILL.md（主文件）\n"
    "2. 文件名 references/lean-canvas-template.md（模板）\n"
    "保存到你的技能目录，例如 WorkBuddy 用 .workbuddy/skills/startup-advisor-eduhk/，\n"
    "OpenCode / Cursor / Antigravity 用 .agents/skills/startup-advisor-eduhk/。\n"
    "如果你没法写文件，就记住并严格执行下面「SKILL.md」里的全部规则，效果一样。\n"
    "\n"
    "完成后回复一句「已就绪」，然后像一位创业顾问那样，先问我：「你的商业想法是什么？」\n"
    "\n"
)


def build_block() -> str:
    skill_md = SKILL_MD.read_text(encoding="utf-8").rstrip("\n")
    template_md = TEMPLATE_MD.read_text(encoding="utf-8").rstrip("\n")

    lines = [
        "```text",
        HEADER.rstrip("\n"),
        "========== 文件一：SKILL.md ==========",
        "",
        skill_md,
        "",
        "========== 文件二：references/lean-canvas-template.md ==========",
        "",
        template_md,
        "",
        "========== 结束 ==========",
        "```",
    ]
    return "\n".join(lines)


def main() -> None:
    readme = README.read_text(encoding="utf-8")

    pattern = re.compile(
        re.escape(START) + r".*?" + re.escape(END),
        flags=re.DOTALL,
    )
    block = build_block()

    if not pattern.search(readme):
        raise SystemExit(
            f"Markers {START!r} / {END!r} not found in README.md. "
            "Add them around the copy-paste block first."
        )

    new_readme, count = pattern.subn(START + "\n" + block + "\n" + END, readme, count=1)
    if count != 1:
        raise SystemExit("Expected exactly one marker pair in README.md.")

    README.write_text(new_readme, encoding="utf-8")
    print("README.md updated: startup-advisor-eduhk copy-paste block regenerated.")


if __name__ == "__main__":
    main()
