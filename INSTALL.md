# 📦 Installing an Agent Skill from SkillsLib

This is **Method 2** — the manual route: you place the skill files yourself, instead
of letting the agent install them in Method 1. Most people don't need this.

## What you need to know first

A **skill** is just a folder containing a `SKILL.md` file (and sometimes a
`references/` folder). Put that folder somewhere your AI tool looks, and the tool
finds it automatically.

A skill can live in **one of two places**:

- **User-level (global)** — inside a `~/.agents/skills/` folder in your home
  directory. This is the default route in the steps below: it makes the skill
  available in *every* project on this machine, with no project folder needed.
- **Project-level** — inside a `.agents/skills/` folder in one of your projects.
  It travels with the project (e.g. when you share or clone a repo), so a whole
  team gets the same skills. Use this only if you want that.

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

1. Open the repository page: <https://github.com/drhycheung/SkillsLib>
2. Click the green **Code** button, then **Download ZIP**.
3. Unzip the file. You get a folder named `SkillsLib-main/` (or similar) that
   contains `.agents/skills/`.

This is the easiest option on Windows and on phones/tablets that have a file
manager.

### Option B — Clone with Git (for developers who already have Git)

```bash
git clone https://github.com/drhycheung/SkillsLib.git
```

This creates a `SkillsLib/` folder with the same contents.

## Step 2 — Choose global or project-level

The goal is to place the skill folder where your tool will find it. There are two
ways, and you only need **one**.

> **`your-project` is just a placeholder**, not a folder you have to create
> specially — it means whatever directory you open in your AI tool.

### Option A — Global (default, available in every project)

Put the skill in your home directory so it works in every project on this
machine, with no project folder needed. The folder is `~/.agents/skills/` (that
is a hidden folder, `.agents`, right inside your home directory).

**macOS / Linux:**

```bash
mkdir -p ~/.agents/skills
cp -r SkillsLib/.agents/skills/startup-advisor-eduhk ~/.agents/skills/
```

**Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse "SkillsLib\.agents\skills\startup-advisor-eduhk" "$HOME\.agents\skills\"
```

> **Note on tool-specific global folders:** most agents read `~/.agents/skills/`,
> but some also have their own home-directory folder. Claude Code uses
> `~/.claude/skills/`; WorkBuddy uses `~/.workbuddy/skills/`. If you use one of
> those, copy into its folder instead (or into both). See the table in
> [Tool differences](#tool-differences) for the exact per-tool paths.

### Option B — Project-level (optional, travels with the repo)

Use this if you want the skill committed alongside a specific project and shared
with anyone who clones that project.

**B1. Drag and drop (every system)**

In your file manager, drag the skill folder (e.g. `startup-advisor-eduhk`) into
your project's `.agents/skills/` folder. Create the `.agents/skills/` folder
first if it does not exist.

**B2. Command line**

The commands differ between systems:

**macOS / Linux:**

```bash
mkdir -p your-project/.agents/skills
cp -r SkillsLib/.agents/skills/startup-advisor-eduhk your-project/.agents/skills/
```

**Windows (PowerShell) — do not use `cp` or `mkdir -p`, those are Unix commands:**

```powershell
New-Item -ItemType Directory -Force -Path "your-project\.agents\skills" | Out-Null
Copy-Item -Recurse "SkillsLib\.agents\skills\startup-advisor-eduhk" "your-project\.agents\skills\"
```

If you used **Option A — Download ZIP**, replace `SkillsLib/` with the unzipped
folder name (e.g. `SkillsLib-main/`).

## Step 3 — Open the project and trigger the skill

1. Open your project (for project-level installs) — or any project (for global
   installs) — in your AI tool.
2. Trigger the skill by **describing your task** in your own words, or by
   **calling it by name** using your tool's syntax (table below).

A skill is usable **only after** its folder is in a place the tool reads — this
is the same for every tool.

## Tool differences

The folder format is identical across tools. Three things differ: **where the
project-level folder lives**, **where the user-level (global) folder lives**, and
**how you call a skill by name**.

| Tool | Project-level folder | User-level (global) folder | Call by name |
|---|---|---|---|
| **Antigravity** | `.agents/skills/` | `~/.gemini/config/skills/` | `/name` |
| **Cursor (Grok Build)** | `.agents/skills/` or `.cursor/skills/` | `~/.agents/skills/` or `~/.cursor/skills/` | `/name` |
| **OpenCode** | `.opencode/skills/` (also reads `.agents/skills/`) | `~/.agents/skills/` (also `~/.config/opencode/skills/`) | `@name` |
| **Claude Code** | `.claude/skills/` | `~/.claude/skills/` | `/name` |
| **OpenAI Codex** | `.agents/skills/` | `~/.agents/skills/` | `$name` |
| **WorkBuddy** | `.workbuddy/skills/` (desktop) | `~/.workbuddy/skills/` | skills panel + natural language |

Notes:

- **Project-level vs global** — the project-level folder travels with the repo
  and is shared with anyone who clones it; the global folder is personal to your
  machine and not committed anywhere. Most tools read both, and the project-level
  copy wins if the same skill name appears in both places.
- **Shared folder** — many agents also read `~/.agents/skills/` (global) and
  `.agents/skills/` (project), so copying there once often covers several tools.
- **Antigravity phone/web app** — you cannot place a folder into a project from
  the phone. Use the copy-paste page instead.
- **WorkBuddy phone app** — reads the skills installed on the connected computer:
  install on the desktop, then connect the phone with the same account.
- **Not listed** — any tool that follows the
  [Agent Skills specification](https://agentskills.io/clients) can read these
  folders; place the folder in `.agents/skills/<skill-name>/` or
  `~/.agents/skills/<skill-name>/` and check that tool's docs for its trigger
  syntax.

## Verifying the install

Check the folder is in a place your tool reads. Global installs (the default)
live in your home directory; project-level installs live inside the project.

```bash
# Global install (default)
ls -la ~/.agents/skills/<skill-name>/

# Project-level install
ls -la .agents/skills/<skill-name>/
```

Replace `<skill-name>` with the name of the skill's folder. You should see its
`SKILL.md` file (and a `references/` folder where applicable).

The `SKILL.md` file contains YAML frontmatter (name, description, version),
usage instructions, a step-by-step workflow, a quality checklist, and boundaries.

## Troubleshooting

### Skill not loading

- Ensure the folder is in a location your tool reads: `~/.agents/skills/` in your
  home directory (global, default), or `.agents/skills/` in the project root
  (project-level). See the [Tool differences](#tool-differences) table.
- Check `SKILL.md` has valid YAML frontmatter between `---` markers.
- Confirm the skill name matches the folder name.

### Wrong language output

Most skills reply in the language you use. For example, the lesson-design skill
writes a Chinese plan when you request in Chinese, and an English plan when you
request in English.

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
