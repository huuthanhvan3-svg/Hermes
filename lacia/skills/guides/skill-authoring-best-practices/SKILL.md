---
name: skill-authoring-best-practices
description: >
  16 patterns for writing better Hermes skills, drawn from real mistakes
  made building hermes-markdown-lint-skill and opencode-markdown-formatter-skill.
  Covers versioning, frontmatter, lint.sh design, documentation, commit hygiene,
  table pipe spacing (MD060), and hub→KB integration.
compatibility: hermes
metadata:
  version: "1.1.0"
  author: CodeSigils
  tags: [skill-authoring, best-practices, markdownlint]
  related_skills: [hub-explorer, skill-creator-guide]
---

# Skill Authoring Best Practices

Lessons learned from building, breaking, and fixing hermes-markdown-lint-skill
and opencode-markdown-formatter-skill. These patterns apply to any skill author.

---

## 1. Read Existing Skills Before Writing

Before authoring a new skill, read at least 3 existing skills in the same category.
Pay attention to frontmatter fields, `## When to Use` sections, file structure
conventions, and CLI entry point patterns.

**What went wrong:** Both repos were written without reading any reference skills.
This led to fabricated rule tables, wrong conventions, and missing standard sections.

**Fix:** Always `skill_view(name)` for 2-3 similar skills first.

---

## 2. Use Real, Verifiable Version Numbers

Never guess a version number. Always verify with the actual package manager.

```bash
# Wrong — 0.35.0 was invented
MARKDOWNLINT_VERSION="0.35.0"

# Right — query the registry first
npm view markdownlint-cli2 version
# → 0.22.1
MARKDOWNLINT_VERSION="0.22.1"
```

Version numbers that don't exist cause CI failures and erode trust.

---

## 3. Keep SKILL.md Frontmatter Minimal and Valid

The official spec only recognizes these frontmatter fields:

| Field | Required | Notes |
| :--- | :--- | :--- |
| `name` | Yes | Lowercase, hyphens, max 64 chars |
| `description` | Yes | Max 1024 chars, multi-line with `>` |
| `license` | No | e.g. `MIT` |
| `compatibility` | No | e.g. `hermes` or `opencode` |
| `metadata` | No | Arbitrary string→string map |

Everything else is ignored. Put `version`, `author`, `tags` inside `metadata:`.

```yaml
---
name: my-skill
description: >
  One-line summary. More detail here.
compatibility: hermes
metadata:
  version: "1.0.0"
  author: CodeSigils
---
```

---

## 4. Test Your lint.sh Before Shipping

Every skill with a CLI entry point needs automated tests. At minimum:

- `--check` exits 0 on clean files
- `--check` exits non-zero on dirty files
- `--fences` detects empty openers and mismatched closers
- `--validate` detects column mismatches

```bash
# Verify --check on a clean file
./lint.sh --check SKILL.md && echo "PASS"

# Verify --fences catches a known bad fence
./lint.sh --fences test-bad-fence.md; echo "Exit: $?"

# Verify --validate catches mismatched columns
./lint.sh --validate test-bad-table.md; echo "Exit: $?"
```

---

## 5. Separate Mutually Exclusive Modes in CLI Tools

```bash
# Wrong — fences and validate conflict; && stops on first failure
./lint.sh --fences --validate && echo "All clean"

# Right — if/elif makes them mutually exclusive
if [[ "$MODE" == "fences" ]]; then
    check_fences
elif [[ "$MODE" == "validate" ]]; then
    validate_tables
else
    fix-tables.js || true
    pad-tables.js || true
    npx markdownlint-cli2 ...
fi
```

---

## 6. Document What You Actually Enforce

| What we said | What was true |
| :----------- | :------------ |
| "MD055 enabled" | MD055 was disabled everywhere |
| "MD061–MD070" rules | These rules don't exist |
| "50 rules enforced" | Most were defaulted or disabled |

**Fix:** Read your actual config file. Document only what's in it.

---

## 7. Avoid Redundant Documentation

| File | Purpose |
| :--- | :------ |
| `SKILL.md` | Full skill definition for the AI agent |
| `AGENTS.md` | Project-level instructions for AI agents |
| `README.md` | Human quick reference (link to SKILL.md) |

hermes README.md was 9KB of duplicated content. Trimmed to 1.5KB.

---

## 8. Use Absolute Paths in Environment Variables

```bash
# Wrong — relies on cwd
SKILL_DIR="."  # breaks when called from /tmp

# Right — resolve relative to script location
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_DIR="$(dirname "$SCRIPT_DIR")"
```

---

## 9. Pin Exact Dependency Versions

```bash
# Wrong — ranges break reproducibility
pnpm add markdownlint-cli2          # latest
npm install markdownlint-cli2@^0.22.0  # range

# Right — exact version, verified
pnpm add -D markdownlint-cli2@0.22.1
```

---

## 10. Keep Entry Commands Obvious

```bash
show_help() {
    cat <<'EOF'
Usage: lint.sh [options] <path>

Options:
  --check       Read-only lint check (exit 0 if clean)
  --all         Recursively process all .md files
  --fences      Check code fence integrity only
  --validate    Validate table column consistency
  --version     Show pinned markdownlint-cli2 version
EOF
}
```

---

## 11. Apply Your Own Lint Rules to Your Skill

```bash
# Pre-commit hook
#!/bin/bash
./lint.sh --check "$1" || exit 1
```

Neither repo applied their own lint rules to themselves. The skills contained
violations that would have been caught by their own tools.

---

## 12. One Concern Per Commit

| Good commits | Bad commits |
| :----------- | :----------- |
| "fix: correct MD055 documentation" | "fix: MD055, versions, fences, tables" |
| "refactor: rewrite lint.sh pipeline" | "misc fixes" |

---

## 13. Match the User's Communication Style

Encode the user's format/verbosity preferences in the skill body, not just memory.
Memory captures situation; skills capture how to do the task for this user.

**Example:** User prefers terse, single-line or short-command responses.
Skill should say: "Give concise answers. Prefer one-liners. Avoid tables unless the user asks for them."

If a user says "stop doing X" or "this is too verbose", the governing skill needs the
correction embedded so the next session starts already knowing.

---

## 14. Don't Assume Unverified Features Exist

Before spending time on a feature you read about in ONE skill's docs:

1. Verify it exists in the core hermes codebase (`hermes-agent/`, `hermes_cli/`)
2. Check if it's only implemented in one optional skill (not core)
3. If only in one optional skill, it's NOT a general platform feature

**Real case:** `skills.always_load` appears in `kanban-video-orchestrator`'s docs. It is
NOT implemented in core hermes (no hits in `agent/` or `hermes_cli/` Python files).
It is kanban-orchestrator-specific profile config, not a general directive system.

**Rule:** If you can't find it in core, it's not a general feature. Move on.

---

## 15. Use the Local Hub Index Cache for Skill Discovery

The Hermes hub has ~2043 skills. Do NOT make network calls to browse them.
Use the local cache instead:

```python
import json
from pathlib import Path

hub = json.load(open(Path.home() / ".hermes/skills/.hub/index-cache/hermes-index.json"))
skills = hub if isinstance(hub, list) else hub.get("skills", hub.get("data", []))

keyword = "docker"  # change this
matches = [s for s in skills if keyword.lower() in s.get("name", "").lower()
           or keyword.lower() in s.get("description", "").lower()]
matches.sort(key=lambda s: (s.get("source") != "official", s.get("name", "")))
for s in matches[:5]:
    print(f"[{s.get('source', '?')}] {s.get('name')}: {s.get('description', '')[:55]}")
```

**Trust priority:** `official` > `github` > others.

- [ ] Skill discovery uses local hub cache, not network calls

## 16. Use Correct Table Pipe Spacing (MD060)

MD060 (table-column-style) requires spaces on both sides of every pipe inside the
separator row:

```
# WRONG — no space inside pipes (compact style)
| :---- | :------- | :---- |

# RIGHT — space on both sides of every pipe
| :--- | :--- | :--- |
```

This is a common copy-paste error when creating tables. The wrong form looks
cleaner but fails MD060. The right form has a space after the opening pipe
and before the closing pipe on every cell.

```

## 17. Building Class-Level Knowledge Bases

When building a KB from scratch (like hermes-skill-hq), follow the structured
sequence in `references/kb-building-methodology.md`:

- **Plan first** — write the structure, roles, and design decisions. Get approval before building.
- **Build DESCRIPTIONS.md first** — every directory needs one so `skills_list` shows signal, not just "(no description)".
- **Self-register** — add to hub/external_dirs, run `/reset`, verify with `hermes skills list`.
- **Name = path** — repo name, directory name, and skill name all match.

---

## Summary Checklist

Before publishing or updating a skill, verify:

- [ ] Read 3+ reference skills in the same category
- [ ] Version numbers verified via package registry
- [ ] Frontmatter follows official spec
- [ ] lint.sh tested for all modes
- [ ] Modes are mutually exclusive (if/elif, not &&)
- [ ] Pipeline steps use `||` not `&&`
- [ ] Documentation matches actual config
- [ ] README is trimmed and links to SKILL.md
- [ ] Paths resolve relative to script location
- [ ] Exact versions pinned
- [ ] --help text documents all flags
- [ ] Own lint rules applied to own files
- [ ] One concern per commit
- [ ] Style/verbosity matches user preferences
- [ ] Feature claims verified in core hermes (not just one optional skill)
- [ ] Skill discovery uses local hub cache, not network calls
