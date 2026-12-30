# AGENTS.md — Repository maintenance rules for AI agents

This file tells any AI agent (and human contributor) how to keep this repository
consistent. Follow these rules when editing this repo.

## Single source of truth for skills

The real skill files live under `.agents/skills/<skill>/`. These files are the
**single source of truth**.

`README.md` contains a student-facing "copy and paste" block for the
`startup-advisor-eduhk` skill. That block is **generated**, not hand-written.

### After editing a skill, re-sync README.md

Whenever you change any file under `.agents/skills/startup-advisor-eduhk/`
(especially `SKILL.md` or `references/lean-canvas-template.md`), regenerate the
copy-paste block in `README.md` immediately:

```bash
python3 scripts/sync_readme_skill.py
```

Do not hand-edit the generated block in `README.md`. It sits between these HTML
comment markers; the script owns everything inside them:

<!-- SKILL:startup-advisor-eduhk:START -->
<!-- SKILL:startup-advisor-eduhk:END -->

## What the script does

`scripts/sync_readme_skill.py` reads the skill's `SKILL.md` and
`references/lean-canvas-template.md`, rebuilds the copy-paste block, and writes
it back between the markers. It is idempotent (running it twice produces no
change). If the markers are missing, the script exits with an error.

## Adding a new skill to the copy-paste treatment

If another skill needs the same README treatment, extend the script with its own
marker pair rather than writing a second script that duplicates the logic.
