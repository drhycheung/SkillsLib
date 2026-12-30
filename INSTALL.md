# 📦 Installing an Agent Skill from PromptLib

This is **Method 2** — the manual route: you place the skill files yourself, instead
of letting the assistant install them in Method 1. Most people don't need this.
See the [available skills table](#available-skills) below for each skill's
copy-paste page.

## What you need to know first

A **skill** is just a folder containing a `SKILL.md` file (and sometimes a
`references/` folder). Put that folder into your project, and your AI tool finds
it automatically.

This repository stores its skills under `.agents/skills/<skill-name>/`.

Two terms used below:

- **your-project** — a placeholder for *your own project folder*: the folder you
  open in your AI tool. When you see `your-project` in a command, replace it with
  the real path to that folder.
- **the skill folder** — e.g. `.agents/skills/startup-advisor-eduhk/`, the folder
  inside this repository that holds one skill.

## Step 1 — Get the skill onto your computer

Pick **one** of these. Option A needs no commands and works on every system.

### Option A — Download the repository (no commands needed)

1. Open the repository page: <https://github.com/drhycheung/PromptLib>
2. Click the green **Code** button, then **Download ZIP**.
3. Unzip the file. You get a folder named `PromptLib-main/` (or similar) that
   contains `.agents/skills/`.

This is the easiest option on Windows and on phones/tablets that have a file
manager.

### Option B — Clone with Git (for developers who already have Git)

```bash
git clone https://github.com/drhycheung/PromptLib.git
```

This creates a `PromptLib/` folder with the same contents.

## Step 2 — Put the skill folder into your project

The goal is the same on every system: copy the skill folder so that
`your-project/.agents/skills/startup-advisor-eduhk/` exists.

### Option A — Drag and drop (every system)

In your file manager, drag the skill folder (e.g. `startup-advisor-eduhk`) into
your project's `.agents/skills/` folder. Create the `.agents/skills/` folder
first if it does not exist.

### Option B — Command line

The commands differ between systems:

**macOS / Linux:**

```bash
mkdir -p your-project/.agents/skills
cp -r PromptLib/.agents/skills/startup-advisor-eduhk your-project/.agents/skills/
```

**Windows (PowerShell) — do not use `cp` or `mkdir -p`, those are Unix commands:**

```powershell
New-Item -ItemType Directory -Force -Path "your-project\.agents\skills" | Out-Null
Copy-Item -Recurse "PromptLib\.agents\skills\startup-advisor-eduhk" "your-project\.agents\skills\"
```

If you used **Option A — Download ZIP**, replace `PromptLib/` with the unzipped
folder name (e.g. `PromptLib-main/`).

## Step 3 — Open the project and trigger the skill

1. Open `your-project` in your AI tool.
2. Trigger the skill by **describing your task** in your own words, or by
   **calling it by name** using your tool's syntax (table below).

A skill is usable **only after** its folder is in the project — this is the same
for every tool.

## Tool differences

The folder format is identical across tools. Only two things differ: **which
directory the tool reads**, and **how you call a skill by name**.

| Tool | Project-level folder it reads | Call by name |
|---|---|---|
| **Antigravity** | `.agents/skills/` | `/name` |
| **Cursor (Grok Build)** | `.agents/skills/` or `.cursor/skills/` | `/name` |
| **OpenCode** | `.opencode/skills/` (also reads `.agents/skills/`) | `@name` |
| **Claude Code** | `.claude/skills/` | `/name` |
| **OpenAI Codex** | `.agents/skills/` | `$name` |
| **WorkBuddy** | `.workbuddy/skills/` (desktop) | skills panel + natural language |

Notes:

- **Antigravity phone/web app** — you cannot place a folder into a project from
  the phone. Use the copy-paste page instead.
- **WorkBuddy phone app** — reads the skills installed on the connected computer:
  install on the desktop, then connect the phone with the same account.
- **Not listed** — any tool that follows the
  [Agent Skills specification](https://agentskills.io/clients) can read these
  folders; place the folder in `.agents/skills/<skill-name>/` and check that
  tool's docs for its trigger syntax.

## Available skills

| Skill | Folder | Purpose | Copy-paste page |
|---|---|---|---|
| **lesson-design** | `.agents/skills/lesson-design/` | Design university lesson plans with constructive alignment and Bloom's taxonomy | [skills/lesson-design.skill.md](skills/lesson-design.skill.md) |
| **startup-advisor-eduhk** | `.agents/skills/startup-advisor-eduhk/` | Coach student startups through a lean canvas and lean startup timeline | [skills/startup-advisor-eduhk.skill.md](skills/startup-advisor-eduhk.skill.md) |
| **mr-socrates** | `.agents/skills/mr-socrates/` | Socratic tutoring for active learning | [skills/mr-socrates.skill.md](skills/mr-socrates.skill.md) |
| **test-gen** | `.agents/skills/test-gen/` | Generate ILO-aligned MCQs and long questions | [skills/test-gen.skill.md](skills/test-gen.skill.md) |
| **big-buddha** | `.agents/skills/big-buddha/` | Life advice through a Buddha persona (中文) | [skills/big-buddha.skill.md](skills/big-buddha.skill.md) |
| **yangming-bot** | `.agents/skills/yangming-bot/` | Life advice through a Wang Yangming persona (中文) | [skills/yangming-bot.skill.md](skills/yangming-bot.skill.md) |

## Verifying the install

```bash
ls -la .agents/skills/<skill-name>/
```

Replace `<skill-name>` with the skill's folder name, for example
`startup-advisor-eduhk`, `mr-socrates`, `lesson-design`, `test-gen`, `big-buddha`,
or `yangming-bot`. You should see its `SKILL.md` file (and a `references/` folder
where applicable).

The `SKILL.md` file contains YAML frontmatter (name, description, version),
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
