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

## Install a skill into your project

All tools read skills from `.agents/skills/<skill-name>/` in your project root.
Three options to get the folder there:

### Option 1 — Clone the whole repository

```bash
git clone https://github.com/drhycheung/PromptLib.git
cd PromptLib
```

Open the repository (or copy the folders you want) in your tool.

### Option 2 — Copy one skill folder

```bash
# Choose the skill you want and copy its folder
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

Once the folder is in your project, open the project in your tool and either:

- describe your task in your own words, and the tool loads the matching skill; or
- type `/skill-name` (in tools that support slash commands, e.g. Antigravity).

The skill is usable **only after** its folder is in the project — regardless of
the tool. Typing `/skill-name` before installing the folder will not find it.

## Tool-specific notes

### OpenCode

Install from [opencode.ai](https://opencode.ai/docs/installation), place the
`.agents/skills/` folder in your project root, then:

```bash
cd your-project
opencode
```

Make a relevant request and OpenCode loads the matching skill automatically.

### Cursor

Install from [cursor.sh](https://cursor.sh), place `.agents/skills/` in your
project root, enable Agent Skills support in Cursor settings, then make a
relevant request.

### Antigravity (Google)

Antigravity reads `.agents/skills/` from the workspace you open. As with the
other tools, the skill is available only after the folder is in the project.
On the phone app, use the copy-paste page for a skill instead.

### WorkBuddy

Install the skill folder into the skills directory on the desktop app, then
connect your phone with the same account if you want to use it from the phone.

### Other tools

Any tool that supports the [Agent Skills specification](https://agentskills.io/clients)
can read these skills. Check your tool's documentation for the exact location.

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
