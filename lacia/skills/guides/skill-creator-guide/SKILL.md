---
name: skill-creator-guide
description: >
  Guide for Anthropic's skill-creator — an eval-driven skill authoring system with
  subagents, grading, benchmarks, and description optimization. Pairs with the KB's
  skill-authoring-best-practices (patterns/anti-patterns) to form a complete skill
  authoring toolkit. For AI agents and humans.
compatibility: hermes
metadata:
  version: "1.0.0"
  author: CodeSigils
  purpose: guide
  tags: [skill-authoring, eval, benchmarks, grading]
  related_skills: [skill-authoring-best-practices, kb-architecture, hub-explorer]
---

# skill-creator — KB Guide

**Installed at:** `~/.hermes/skills/skill-creator/`
**KB companion:** `~/.hermes/kb/guides/skill-authoring-best-practices/`

---

## What It Is

Anthropic's official skill authoring system built around **eval-driven iteration**.
The idea: write a draft skill, run it against realistic test prompts, grade the
outputs quantitatively, get human feedback, rewrite, repeat.

Unlike a template or checklist, skill-creator is a **full pipeline** with
subagents, benchmarks, grading, and an HTML viewer. It lives alongside the KB's
pattern guides as the *formal process* layer.

---

## How It Fits with the KB

| Layer | What it provides | Used when |
| :--- | :--- | :--- |
| **KB: patterns** | 15 anti-patterns, conventions, frontmatter spec | Writing/skriting a skill |
| **KB: architecture** | Directory structure, discovery flow, integration | Organizing skills, KB maintenance |
| **skill-creator** | Eval framework, grading, benchmarks, description optimization | Validating and iterating on a skill |

**Use both together.** KB teaches you *how* to write good skills.
skill-creator helps you *verify* they actually work.

---

## System Components

```
skill-creator/
├── SKILL.md                          ← entry point (485 lines)
├── agents/
│   ├── grader.md                     ← evaluates assertions against outputs
│   ├── comparator.md                  ← blind A/B comparison between versions
│   └── analyzer.md                    ← post-hoc analysis of why winner won
├── references/
│   └── schemas.md                     ← JSON schemas for evals, grading, benchmark
├── scripts/
│   ├── aggregate_benchmark.py        ← merges runs into benchmark.json
│   ├── run_loop.py                    ← description optimization loop
│   ├── generate_review.py             ← HTML eval viewer (server or static)
│   ├── run_eval.py                    ← single eval run
│   ├── package_skill.py               ← packages skill as .skill file
│   ├── improve_description.py         ← standalone description optimizer
│   └── quick_validate.py              ← fast validation without subagents
├── eval-viewer/
│   ├── generate_review.py             ← the viewer (same as scripts/)
│   └── viewer.html                   ← the review UI (base64 embedded)
└── assets/
    └── eval_review.html              ← description eval query reviewer
```

---

## The Core Loop

```
Draft skill → Write evals → Run (with skill + baseline) →
Grade → Viewer review → Rewrite → Repeat → Optimize description
```

Steps in detail:

### 1. Draft

Write the SKILL.md. Use KB patterns (skill-authoring-best-practices) for
conventions. skill-creator adds: test prompts, output formats, example inputs.

### 2. Write Evals

Save to `evals/evals.json` in the skill directory:

```json
{
  "skill_name": "my-skill",
  "evals": [
    {
      "id": 1,
      "prompt": "User's realistic task prompt",
      "expected_output": "What success looks like",
      "files": ["evals/files/sample.pdf"],
      "expectations": ["The output includes X", "The skill used script Y"]
    }
  ]
}
```

**Realistic prompts matter more than clever assertions.** See skill-creator's
SKILL.md lines 138-159 for what makes a good eval prompt.

### 3. Run

Spawn two subagents per eval — **with skill** and **baseline** (no skill):

```
Iteration 1:  <skill>-workspace/iteration-1/eval-0/with_skill/
                                          eval-0/without_skill/
              <skill>-workspace/iteration-1/eval-1/with_skill/
                                          eval-1/without_skill/
Iteration 2:  <skill>-workspace/iteration-2/...
```

Capture `total_tokens` and `duration_ms` from the task notification into
`timing.json` immediately — this data is only available once.

### 4. Grade

Spawn grader subagent per run (reads `agents/grader.md`), or write a script
for programmatically verifiable assertions. Save `grading.json` next to outputs.

### 5. Aggregate

```bash
python -m scripts.aggregate_benchmark \
  <workspace>/iteration-N --skill-name <name>
```

Produces `benchmark.json` and `benchmark.md`.

### 6. Viewer

```bash
# Headless / coworker (this user's environment)
python <skill-creator>/eval-viewer/generate_review.py \
  <workspace>/iteration-N \
  --skill-name "my-skill" \
  --benchmark <workspace>/iteration-N/benchmark.json \
  --static /tmp/eval_results.html

# Interactive (with display)
python <skill-creator>/eval-viewer/generate_review.py \
  <workspace>/iteration-N --skill-name "my-skill" \
  --benchmark <workspace>/iteration-N/benchmark.json
```

For coworker: generate static HTML, deliver the path to the user.

### 7. Feedback & Iterate

Read `feedback.json` (coworker: download from viewer, copy to workspace).
Empty feedback = approved. Rewrite based on specific complaints.

---

## For This User's Environment

**Cowork/Hermes constraints:**

- No display/browser — always use `--static <path>` for the viewer
- Has subagents — parallel execution works
- Description optimization (`run_loop.py`) needs `claude -p` which requires
  Claude Code CLI — skip unless Claude Code is available
- `quick_validate.py` is the lightweight alternative when subagents aren't
  worth the overhead

**Quick validate** (no subagents):

```bash
python <skill-creator>/scripts/quick_validate.py \
  --skill-path <path-to-skill> \
  --eval-file <path-to-evals.json>
```

Good for a first sanity check before running the full eval loop.

---

## When to Use Full Loop vs Quick Validate

| Scenario | Approach |
| :------- | :------- |
| First draft of a new skill | Quick validate first, full loop if it looks promising |
| Iterating on an existing skill | Full eval loop — need baselines to prove improvement |
| Subjective outputs (writing style, design) | Skip benchmarks, just run with-skill and present outputs inline |
| Objective outputs (file transforms, data extraction) | Full loop with grading |
| User says "just vibe with me" | Skip evals entirely, iterate informally |

---

## Description Optimization

After a skill is working, optimize its triggering accuracy:

1. Generate 20 eval queries (8-10 should-trigger, 8-10 should-not-trigger)
2. Review with user via `assets/eval_review.html`
3. Run optimization loop:

```bash
python -m scripts.run_loop \
  --eval-set <path-to-trigger-eval.json> \
  --skill-path <path-to-skill> \
  --model <current-model-id> \
  --max-iterations 5 --verbose
```

1. Apply `best_description` from the JSON output to SKILL.md frontmatter.

**Requires Claude Code CLI** (`claude -p`). Skip on Hermes unless Claude Code
is available.

---

## Package a Finished Skill

```bash
python <skill-creator>/scripts/package_skill.py <path-to-skill-folder>
```

Outputs a `.skill` file. Install with:

```bash
hermes skills install /path/to/output.skill
```

For in-repo skills (shipping with hermes-agent), use `write_file` + `git add`
instead.

---

## KB Integration Points

| KB action | skill-creator step |
| :-------- | :----------------- |
| Before writing | Read KB's skill-authoring-best-practices (patterns) |
| After drafting | Write evals.json |
| After running evals | Review outputs + KB's patterns for what's wrong |
| After iteration 1 | Use KB's patterns to guide rewrites |
| Skill finished | Package + add to KB's index/INDEX.md |

---

## Common Pitfalls

- **Non-discriminating assertions**: An assertion that passes 100% with and
  without the skill measures nothing. Grader flags these.
- **Overfit evals**: Skills that only work for the test prompts are useless.
  Use 3-5 diverse test cases. Generalize from feedback, don't overfit.
- **Capturing timing data too late**: The `duration_ms` from the task
  notification is only available once. Save it immediately to `timing.json`.
- **Viewing benchmark.json manually**: The viewer exists for a reason —
  generate it and deliver it, don't try to eyeball the JSON.
- **Skipping the grader**: Assertions checked by eye are unreliable. Run the
  grader or write a verification script.

---

## Quick Reference

| Action | Command |
| :------ | :------ |
| Validate quickly | `python -m scripts.quick_validate --skill-path X --eval-file Y` |
| Aggregate benchmark | `python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name X` |
| Generate viewer (coworker) | `python .../generate_review.py <workspace> --static /tmp/out.html` |
| Generate viewer (interactive) | `python .../generate_review.py <workspace> --skill-name X --benchmark B` |
| Package skill | `python -m scripts.package_skill <path>` |
| Optimize description | `python -m scripts.run_loop --eval-set X --skill-path Y --model Z` |

---

## Related

- `skill-authoring-best-practices` — 15 patterns for writing skills
- `kb-architecture` — how this fits in the KB + hub system
- `hub-explorer` — find existing skills before creating new ones
