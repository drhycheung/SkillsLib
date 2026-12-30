# 📦 Installing Agent Skills from PromptLib

This guide covers **Way 2** — installing a skill as a proper file so your AI
assistant loads it automatically. If you just want to try a skill on your phone
without any setup, use the **copy-paste** page for that skill instead (see the
[available skills table](#available-skills) below).

## What are Agent Skills?

Agent Skills are structured, reusable prompts that define specific capabilities
for AI assistants. They follow the [Agent Skills specification](https://agentskills.io/specification)
and work with any compatible tool.

Each skill is a folder containing:

- `SKILL.md` — the main skill definition with frontmatter metadata
- `references/` — optional supporting documents (templates, guides, examples)

This repository stores its skills under `.agents/skills/<skill-name>/`, which is
the cross-tool standard location. Most tools read it directly or with a simple
symlink.

## Install a skill into your project

### Option 1 — Clone the whole repository

```bash
git clone https://github.com/drhycheung/PromptLib.git
cd PromptLib
```

Open the repository in your tool, or copy the skill folder you want elsewhere.

### Option 2 — Copy one skill folder

```bash
mkdir -p your-project/.agents/skills
cp -r PromptLib/.agents/skills/lesson-design your-project/.agents/skills/
```

### Option 3 — Git submodule (teams)

```bash
cd your-project
git submodule add https://github.com/drhycheung/PromptLib.git skills/PromptLib
mkdir -p .agents/skills
ln -s ../skills/PromptLib/.agents/skills/lesson-design .agents/skills/lesson-design
git add .gitmodules skills/ .agents/skills/lesson-design
git commit -m "Add PromptLib lesson-design skill as submodule"
```

Update later:
```bash
git submodule update --remote skills/PromptLib
```

## How to trigger the skill

A skill is usable **only after** its folder is in the project — this is the same
for every tool. Once it is installed, trigger it in one of two ways:

- describe your task in your own words, and the tool loads the matching skill; or
- call it by name, using the syntax your tool uses (see the table below).

## Tool differences

The skill format and the "install before use" rule are identical across tools.
What genuinely differs is (**a**) which directory the tool reads and (**b**) how
you call a skill by name:

| Tool | Reads (project-level) | Call by name | Notes |
|---|---|---|---|
| **Antigravity** | `.agents/skills/` | `/name` | Phone/web remote environment loads repo skills, uploaded skills, or the paired computer's skills; you cannot edit `SKILL.md` on the phone. |
| **Cursor (Grok Build)** | `.agents/skills/` or `.cursor/skills/` | `/name` (via `/` menu) | Personal scope: `~/.agents/skills/` or `~/.cursor/skills/`. |
| **OpenCode** | `.opencode/skills/` (also reads `.agents/skills/`) | `@name` (not `/`) | v2 auto-compat with `.agents/skills/` and `.claude/skills/`. |
| **Claude Code** | `.claude/skills/` | `/name` | Symlink to `.agents/skills/` to share one copy. |
| **OpenAI Codex** | `.agents/skills/` | `$name` / `/skills` | Matches `.agents/skills/` by default. |
| **WorkBuddy** | `.workbuddy/skills/` (desktop) | skills panel + natural language | Phone app reads skills from the connected computer with the same account. |

If your tool is not listed, it supports the
[Agent Skills specification](https://agentskills.io/clients): put the folder in
`.agents/skills/<skill-name>/` and check that tool's docs for its trigger syntax.

### Getting the skill installed (per tool)

- **Antigravity (Desktop/IDE)** — open the repo; `.agents/skills/` is discovered,
  then type `/skill-name`.
- **Cursor / OpenCode / Claude Code / Codex** — place `.agents/skills/` (or the
  tool's native folder) in the project, open it, then call by name or describe
  the task.
- **WorkBuddy** — import the folder into the desktop app's skills directory
  (`.workbuddy/skills/`), then connect your phone with the same account.

## Available skills

| Skill | Folder | Purpose | Copy-paste page |
|---|---|---|---|
| **lesson-design** | `.agents/skills/lesson-design/` | Design university lesson plans with constructive alignment and Bloom's taxonomy | — |
| **startup-advisor-eduhk** | `.agents/skills/startup-advisor-eduhk/` | Coach student startups through a lean canvas and lean startup timeline | [docs/startup-advisor-eduhk.md](docs/startup-advisor-eduhk.md) |

## Verifying the install

```bash
ls -la .agents/skills/lesson-design/
# SKILL.md
# references/
```

The `SKILL.md` file includes YAML frontmatter (name, description, version),
usage instructions, a step-by-step workflow, a quality checklist, and boundaries.

## Troubleshooting

### Skill not loading

- Ensure `.agents/skills/` is in your project root.
- Check `SKILL.md` has valid YAML frontmatter between `---` markers.
- Confirm the skill name matches the folder name.

### Wrong language output

Most skills reply in the language you use. For example, `lesson-design` writes a
Chinese plan when you request in Chinese, and an English plan when you request in
English.

### Output doesn't match the template

Some sections are omitted when not applicable; the skill renumbers sections so
they stay consecutive.

## Contributing

1. Follow the [Agent Skills specification](https://agentskills.io/specification).
2. Structure your skill as:
   ```
   .agents/skills/your-skill-name/
   ├── SKILL.md
   └── references/
       └── (supporting files)
   ```
3. Add eval cases in `evals/your-skill-name/cases.json`.
4. Submit a pull request.

## Further reading

- [Agent Skills Specification](https://agentskills.io/specification)
- [Agent Skills Quickstart](https://agentskills.io/skill-creation/quickstart)
- [Agent Skills Best Practices](https://agentskills.io/skill-creation/best-practices)
- [OpenCode Documentation](https://opencode.ai/docs/skills/)
