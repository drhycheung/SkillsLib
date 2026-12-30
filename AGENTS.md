# AGENTS.md — Repository maintenance rules for AI agents

This file tells any AI agent (and human contributor) how to keep this repository
consistent. Follow these rules when editing this repo.

## Single source of truth for skills

The real skill files live under `.agents/skills/<skill>/`. These files are the
**single source of truth**.

Each skill that offers a "copy-paste install" has its own page under `skills/`.
That page contains a generated block — **do not hand-edit it**. Pages follow the
pattern `skills/<skill-name>.skill.md` (e.g. `skills/lesson-design.skill.md`,
`skills/startup-advisor-eduhk.skill.md`, `skills/mr-socrates.skill.md`).

`README.md` is the overview only: it links to the install pages and to the skill
folders. It does not embed any skill content. The legacy LLM-chatbot prompts
(Poe, Gemini, ChatGPT, Doubao, Qwen, and similar) live under `prompts/` as
`*.prompt.md`.

### After editing a skill, re-sync its install page

Whenever you change any file under `.agents/skills/<skill>/` (especially
`SKILL.md` or `references/*`), regenerate the copy-paste block in its install
page immediately:

```bash
python3 scripts/sync_install_pages.py
```

Each page's generated block sits between HTML comment markers; the script owns
everything inside them:

<!-- SKILL:<skill-name>:START -->
<!-- SKILL:<skill-name>:END -->

## What the script does

`scripts/sync_install_pages.py` maps each skill to its `skills/` page (see the
`SKILLS` dict), discovers the skill's `SKILL.md` and any `references/*` files
automatically, rebuilds the copy-paste block, and writes it back between the
markers. It is idempotent (running it twice produces no change). If a marker
pair is missing, the script exits with an error.

## Adding a new skill to the copy-paste treatment

When another skill needs the same treatment:

1. Add its mapping to the `SKILLS` dict in `scripts/sync_install_pages.py`.
2. Create a `skills/<skill-name>.skill.md` page with the marker pair
   `<!-- SKILL:<skill-name>:START -->` / `<!-- SKILL:<skill-name>:END -->`.
3. Run `python3 scripts/sync_install_pages.py` to fill the block.
4. Link the page from the `Available Skills` table in `README.md`.

Do not write a second script that duplicates the logic — extend the existing one.
