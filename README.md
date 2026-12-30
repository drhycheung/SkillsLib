# 📚 SkillsLib

A collection of education-oriented AI chatbot prompts and Agent Skills by Dr Cheung.

## What's here

- **Agent Skills** — structured, reusable skills in `.agents/skills/` that work with AI coding agents (OpenCode, Cursor, Antigravity, and other Agent Skills-compatible tools). Each has an install page in [`skills/`](skills/).
- **Legacy chatbot prompts** — the original standalone prompts in [`prompts/`](prompts/) for LLM chatbots such as Poe, Gemini, ChatGPT, Doubao, and Qwen.

## How to install a skill

Two methods. **Method 1 is the default — you paste one block and let the agent
install the skill for you.** Method 2 is the manual route: you place the skill
files yourself.

| Method | Who it's for | What you do |
|---|---|---|
| **1. Copy & paste** (default) | Everyone, any device | Paste one block. The agent installs the skill for you, or follows the rules directly if it cannot write files. |
| **2. Install the files** (optional) | Anyone who wants to place the files themselves | Copy the skill folder into your global skills directory (`~/.agents/skills/`), or a project if you prefer — see [INSTALL.md](INSTALL.md). |

Each skill's copy-paste block is on its own page in [`skills/`](skills/), linked
from the [Available Skills](#available-skills) table below.

## How to trigger a skill

Once a skill is installed, trigger it either way:

- **In your own words** — describe your task naturally (for example, "help me
  build a lean canvas for my app idea"). The agent picks the right skill
  automatically.
- **By name** — call it with your tool's syntax: `/name` in Antigravity, Cursor,
  or Claude Code; `@name` in OpenCode; `$name` in OpenAI Codex; or the skills
  panel in the WorkBuddy app.

A skill only works **after** it is installed (see above).

---

## ✨ Available Skills

Skills are grouped under the same categories as the legacy prompts below; empty
categories are omitted.

### 🧑‍🏫 Teaching design & assessment

| Skill | Purpose | Language | Files | Install page |
|---|---|---|---|---|
| 📝 LessonDesigner | Guided lesson design (LILOs → assessment → activities → plan) | Multilingual | [`.agents/skills/lesson-design/`](.agents/skills/lesson-design/) | [📋 install page](skills/lesson-design.skill.md) |
| ❓ TestGen | ILO-aligned test question generation (MCQ + long questions) | English | [`.agents/skills/test-gen/`](.agents/skills/test-gen/) | [📋 install page](skills/test-gen.skill.md) |

### 🎓 Tutoring & coaching

| Skill | Purpose | Language | Files | Install page |
|---|---|---|---|---|
| 🚀 StartupAdvisorEdUHK | Lean canvas and timeline coaching for student startups | Multilingual | [`.agents/skills/startup-advisor-eduhk/`](.agents/skills/startup-advisor-eduhk/) | [📋 install page](skills/startup-advisor-eduhk.skill.md) |
| 🏛️ MrSocrates | Socratic tutoring for active learning | Multilingual | [`.agents/skills/mr-socrates/`](.agents/skills/mr-socrates/) | [📋 install page](skills/mr-socrates.skill.md) |

### 🧘 Reflection & wellbeing

| Skill | Purpose | Language | Files | Install page |
|---|---|---|---|---|
| 🪷 BigBuddha | Life advice through a Buddha persona | 中文 | [`.agents/skills/big-buddha/`](.agents/skills/big-buddha/) | [📋 install page](skills/big-buddha.skill.md) |
| ☯️ YangmingBot | Life advice through a Wang Yangming persona | 中文 | [`.agents/skills/yangming-bot/`](.agents/skills/yangming-bot/) | [📋 install page](skills/yangming-bot.skill.md) |

---

## 💬 Legacy chatbot prompts (Poe / Gemini / ChatGPT / Doubao / Qwen)

The original standalone prompts now live in [`prompts/`](prompts/) — see the
[legacy prompts index](prompts/README.md) for the full list, grouped by category.
