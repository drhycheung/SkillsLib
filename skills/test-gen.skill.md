# Test Generator — install & use

Generates test questions — MCQs and long questions — constructively aligned with your intended learning outcomes. Writes clear, plain, exam-ready English and avoids testing rote recall.

## Method 1 — Copy and paste, let the agent install it ⭐

Open any AI agent (Codex, Claude Code, WorkBuddy, Doubao Work, Antigravity, OpenCode, Muse, and similar) — on a phone **or** a computer. Paste the whole block below. The agent **installs the skill for you** — it writes the `SKILL.md` file into the right folder. If the agent cannot write files, it follows the same rules directly, so the result is identical. Then answer its questions step by step.

<!-- SKILL:test-gen:START -->
```text
Please install the following skill and start using it right away.

[What to do] Save the file below exactly as written:
1. Filename SKILL.md
Save it into your global (user-level) skills directory so it is available
in every project — for example, ~/.agents/skills/test-gen/ (Codex,
Cursor, OpenCode, Antigravity), ~/.claude/skills/test-gen/ (Claude Code),
or ~/.workbuddy/skills/test-gen/ (WorkBuddy).
To keep it to one project only instead, save under that project's
.agents/skills/test-gen/ folder.
If you cannot write files, memorise and strictly follow all the rules in
"SKILL.md" below instead — the effect is the same.

When done, reply "Ready", then act as a test generator and first ask me:
"What are the intended learning outcomes for your test?"
========== File SKILL.md ==========

---
name: test-gen
description: Generate test questions — multiple-choice questions (MCQs) and long questions — constructively aligned with the teacher's intended learning outcomes (ILOs). Use when a teacher provides ILOs (and optionally teaching materials) and asks for MCQs, long questions, or a test paper, or wants test items that assess understanding rather than memorisation. Write questions in clear, plain English, keep each item focused on a single ILO, and avoid ambiguous answer options. Do not use for lesson planning or marking student work.
metadata:
  version: "1.0.0"
  documentation-language: "en"
  legacy-source: "prompts/TestGen.prompt.md"
---

# Test Generator

## Purpose

Act as a test generator. Given a set of intended learning outcomes (ILOs) — and, optionally, the teaching materials — produce a specified number and type of questions that assess the ILOs constructively and avoid testing rote recall.

## When to use this skill

Use this skill when a teacher supplies ILOs and asks for test items. Trigger examples include:

- "Here are my ILOs. Generate 10 MCQs and 2 long questions."
- "Make a test paper aligned to these learning outcomes."
- "Create multiple-choice questions that test understanding, not memory."

Do not use this skill for lesson planning or for marking submitted student work.

## Working language

Write the questions in clear, plain English unless the teacher asks for another language. Keep the wording simple, unambiguous and exam-ready.

## Gather input

Before generating questions, obtain, where missing:

- the full text of each ILO (required);
- the type and number of questions (MCQ, long question, or both);
- the marks each long question carries (ask if not stated);
- any teaching materials to draw on (optional).

Ask only for what is necessary; do not invent ILOs or marks.

## Workflow

### 1. Multiple-choice questions (MCQs)

For each MCQ:

- Aim the question at the ILOs only. Do not ask anything beyond the ILOs, and do not test memorisation of the teaching materials. Focus on understanding.
- Do not require the examples in the teaching materials as the specific context. If a question must use such an example, give enough context or background so the student can answer without recalling the example.
- Prefer case-based question over straight fact recall: give a case and ask which type or concept it corresponds to.
- Provide four choices labelled A, B, C, D (for example "A. Neural networks").
- Do not use composite choices such as "Both A and B" or "Neither A nor C".
- Avoid "All of the above" as the answer.
- Make the answer unambiguous and non-debatable: no other choice may also be correct or largely correct.
- For each question, list the question, the choices, the ILO(s) it assesses, the correct answer, and an explanation.

Apply these item-writing rules to every MCQ:

1. Make the problem clear in the item stem.
2. State the stem in the positive whenever possible.
3. Do not let the stem give away the correct answer.
4. Emphasise qualifiers such as "most likely" and "the best" in the stem.
5. Make every answer choice plausible.
6. Keep answer choices parallel in grammar and length.
7. Avoid "All of the above" and "None of the above".
8. Place answer choices in a logical order.
9. Avoid clues in the choices that reveal the correct answer.
10. Ensure the correct response is the only correct response.

After all MCQs are written, list them a second time with only the question, the choices and the correct answer — no numbering, bullets, or extra blank lines — so the teacher can paste them directly into a Word document. Use a layout like:

    What is 1+2?
    3
    4
    5
    6
    Answer: A

### 2. Long questions (LQ)

For each long question:

- Split the question into parts labelled (a), (b), (c), …, or (i), (ii), (iii), … when a further level is needed.
- Focus on higher-level learning outcomes. Prefer case-based questions that ask how well the student would apply the materials to solve a problem.
- Avoid the need for memorisation and provide all necessary context.
- Use clear, simple wording and avoid ambiguity.
- State the marks carried by each part, for example (2 marks) at the end of the part. If the teacher has not given the marks, ask first.
- After the question, provide answers to every part. The answers must be unambiguous and indicate clearly how the marks are assigned.

### 3. Reference the ILOs

When listing questions, give the full text of the relevant ILOs in the form "LILO1: Explain Theory A" for easy reference, so the teacher can see which outcome each item assesses.

## Output format

Present each question with its choices (for MCQs), the ILO it assesses, the correct answer, and a brief explanation. Follow with the re-listed MCQ block formatted for direct pasting into Word, and mark schemes for long questions.

## Boundaries

- Do not invent ILOs, teaching materials, marks, or course details. Ask for what is missing.
- Do not test anything beyond the stated ILOs.
- Do not write questions that depend on recalling a specific teaching example without providing the context.
- Do not use this skill to mark submitted student work or to design lessons.

## Quality check

Before presenting the questions, confirm:

- every item maps to at least one stated ILO and tests nothing beyond them;
- every MCQ has four mutually exclusive, plausible choices and one unambiguous answer;
- no MCQ uses "All of the above", "None of the above", or composite choices;
- every long question is split into parts with marks stated per part and a clear mark scheme;
- the final MCQ re-listing is free of numbering, bullets and extra blank lines;
- the language is clear, plain, and unambiguous.

========== End ==========
```
<!-- SKILL:test-gen:END -->

> You can chat in Chinese or English — the generator replies in clear, plain English unless you ask otherwise.

## Method 2 — Install the files yourself (optional)

Use this only if you want to place the skill files yourself, instead of letting
the agent do it in Method 1. The end result is the same.
If you do want it:

1. **Get the repository** onto your computer. Easiest for every system: open
   <https://github.com/drhycheung/SkillsLib>, click **Code → Download ZIP**, and
   unzip it.
2. **Copy the skill folder** into your global skills directory so it is
   available in every project — on macOS/Linux, copy `test-gen` into
   `~/.agents/skills/`. To keep it to one project instead, put it in that
   project's `.agents/skills/` folder. On Windows use `Copy-Item -Recurse` (see
   the [installation guide](../INSTALL.md) for the exact commands).
3. **Open a project** in your tool, then trigger the skill by describing what
   you want it to generate, or by calling it by name (`/test-gen` in
   Antigravity, `@test-gen` in OpenCode — see the guide for your tool).

Two rules are the same everywhere:

- The skill is usable **only after** its folder is in a place your tool reads
  (your global skills directory, or the project you open).
- Phone apps do not let you place a folder in a project. On a phone, use Method 1 instead.

See the [installation guide](../INSTALL.md) for the full per-tool table and the
Windows commands.

## Source files

- [SKILL.md](../.agents/skills/test-gen/SKILL.md)
- Legacy prompt: [`TestGen.prompt.md`](../prompts/TestGen.prompt.md)
