# 📚 PromptLib

A collection of education-oriented AI chatbot prompts and Agent Skills by Dr Cheung.

## What's here

- **Agent Skills** — structured, reusable skills in `.agents/skills/` that work with AI coding assistants (OpenCode, Cursor, Antigravity, and other Agent Skills-compatible tools).
- **Legacy chatbot prompts** — the original standalone prompts (`*.md`) for Poe, Gemini, ChatGPT, and similar bots.

## How to install a skill

Two methods. **Method 1 is the default — you paste one block and let the assistant
install the skill for you.** Method 2 is the manual route: you place the skill
files yourself.

| Method | Who it's for | What you do |
|---|---|---|
| **1. Copy & paste** (default) | Everyone, any device | Paste one block. The assistant installs the skill for you, or follows the rules directly if it cannot write files. |
| **2. Install the files** (optional) | Anyone who wants to place the files themselves | Copy the skill folder into a project — see [INSTALL.md](INSTALL.md). |

Each skill's copy-paste block is on its own page, linked from the
[Available Skills](#available-skills) table below.

## How to trigger a skill

Once a skill is installed, trigger it either way:

- **In your own words** — describe your task naturally (for example, "help me
  build a lean canvas for my app idea"). The assistant picks the right skill
  automatically.
- **By name** — call it with your tool's syntax: `/name` in Antigravity, Cursor,
  or Claude Code; `@name` in OpenCode; `$name` in OpenAI Codex; or the skills
  panel in the WorkBuddy app.

A skill only works **after** it is installed (see above).

---

## ✨ Available Skills

| Skill | Purpose | Language | Files | Copy-paste |
|---|---|---|---|---|
| 📝 LessonDesigner | Guided lesson design (LILOs → assessment → activities → plan) | Multilingual | [`.agents/skills/lesson-design/`](.agents/skills/lesson-design/) | — |
| 🚀 StartupAdvisorEdUHK | Lean canvas and timeline coaching for student startups | Multilingual | [`.agents/skills/startup-advisor-eduhk/`](.agents/skills/startup-advisor-eduhk/) | [📋 install page](docs/startup-advisor-eduhk.md) |
| 🏛️ MrSocrates | Socratic tutoring for active learning | Multilingual | [`.agents/skills/mr-socrates/`](.agents/skills/mr-socrates/) | [📋 install page](docs/mr-socrates.md) |

---

## 💬 Legacy chatbot prompts (Poe / Gemini / ChatGPT)

The original bots. To use them, copy the prompt from any file into a custom bot on your platform of choice. Each file contains the bot's description, welcome message, and full prompt.

### 🧑‍🏫 Teaching design & assessment

| Bot | Purpose | Language | File |
|---|---|---|---|
| 📝 LessonDesigner | Guided lesson design (LILOs → assessment → activities → plan) | English | [LessonDesigner.md](LessonDesigner.md) |
| ❓ TestGen | ILO-aligned test question generation (MCQ + long questions) | English | [TestGen.md](TestGen.md) |

### ✅ Marking & feedback

| Bot | Purpose | Language | File |
|---|---|---|---|
| 💬 FeedbackHelper | Generating student feedback from draft marking comments | English | [FeedbackHelper.md](FeedbackHelper.md) |

### 🎓 Tutoring & coaching

| Bot | Purpose | Language | File |
|---|---|---|---|
| 🎮 LetsLearn | Adaptive learning quiz game with hints and feedback | English | [LetsLearn.md](LetsLearn.md) |
| 🏛️ MrSocrates | Socratic tutoring for active learning | Multilingual | [MrSocrates.md](MrSocrates.md) |
| 🇯🇵 NihongoABC | Japanese translation and learning tutor | EN/中文 → 日本語 | [NihongoABC.md](NihongoABC.md) |
| 🚀 StartupAdvisorEdUHK | Lean canvas and timeline coaching for student startups | English | [StartupAdvisorEdUHK.md](StartupAdvisorEdUHK.md) |

### 🧘 Reflection & wellbeing

| Bot | Purpose | Language | File |
|---|---|---|---|
| 🪷 BigBuddha | Life advice through a Buddha persona | 中文 | [BigBuddha.md](BigBuddha.md) |
| 📊 SWOTReflect_zh | SWOT analysis of work journals, with improvement suggestions | 中文 | [SWOTReflect_zh.md](SWOTReflect_zh.md) |
| ☯️ YangmingBot | Life advice through a Wang Yangming persona | 中文 | [YangmingBot.md](YangmingBot.md) |
