# Hermes Skill Standards

Canonical reference for Hermes skill format, schemas, and authoring conventions.

## Official Standards Sources

| Source | What it defines |
| --- | --- |
| `skill-creator/references/schemas.md` | 8 JSON schemas for skill authoring, evals, and benchmarking |
| `skill-authoring-best-practices` | 16 patterns for writing effective SKILL.md files |
| `skill-creator/SKILL.md` | Eval-driven skill validation workflow |

## SKILL.md Frontmatter Schema

Required fields for every skill's frontmatter:

```yaml
---
name: <skill-name>          # Unique, lowercase, hyphens
description: <one-liner>    # What the skill does
version: <semver>           # e.g. 1.0.0
platforms: [linux, macos]   # OS gating
metadata:
  hermes:
    category: <category>    # e.g. devtools, mlops, creative
    tags: [tag1, tag2]      # Searchable tags
    tier: <tier>           # instant | balanced | powerful | premium
---
```

## JSON Schemas (skill-creator)

Every skill should use these schemas when applicable:

| Schema | File | Purpose |
| --- | --- | --- |
| Eval definitions | `evals/evals.json` | Task prompts + assertions |
| Eval run history | `history.json` | Version progression tracking |
| Grading output | `grading.json` | Per-expectation pass/fail with evidence |
| Executor metrics | `metrics.json` | Tool call counts, steps, output size |
| Timing data | `timing.json` | Wall-clock duration + token counts |
| Benchmark results | `benchmark.json` | Multi-run statistical summaries |
| Blind comparison | `comparison.json` | A/B skill comparison |
| Post-hoc analysis | `analysis.json` | Improvement suggestions |

See `skill-creator/references/schemas.md` for full field definitions.

## Directory Conventions

```
<skill-name>/
├── SKILL.md               # Required — primary instructions
├── DESCRIPTIONS.md        # Optional — machine-readable metadata
├── evals/
│   ├── evals.json         # Eval definitions
│   └── files/             # Test fixtures
└── references/
    ├── templates/         # Output templates
    └── scripts/           # Helper scripts
```

## Skill Tier Reference

| Tier | When to use |
| --- | --- |
| `instant` | Linting, formatting, quick lookups (< 5s) |
| `balanced` | Writing, general tasks |
| `powerful` | Coding, debugging, reviews |
| `premium` | Planning, deep research, multi-file changes |

## Related Guides

- `skill-authoring-best-practices` — 16 patterns for writing SKILL.md
- `skill-creator` skill — validate skills with evals before publishing
- `hub-explorer` — browse the Hermes hub (~2043 skills)
