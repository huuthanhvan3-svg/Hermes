# KB-Building Methodology

How to build a class-level knowledge base from scratch. Derived from building
hermes-skill-hq (hermes-skill-hq/) — the definitive case study.

---

## The Build Sequence

**Do NOT build before planning.** The user must approve the structure before any
file is created.

### Phase 1: Plan (write-only, no execution)

1. Read all existing content in the target area (if any)
2. Write a plan with:
   - Name (class-level, descriptive)
   - What it is + 3 roles
   - Directory structure (ASCII tree)
   - What changes in each file
   - Key design decisions (ask the user to settle)
   - What gets built first

3. Present the plan. Wait for approval.

### Phase 2: Build (after approval)

1. Create all directories first
2. Write DESCRIPTIONS.md files for every new directory
3. Write SKILL.md files (entry points first)
4. Write support files (references/, templates/, scripts/)
5. Update the umbrella SKILL.md to reference new support files

### Phase 3: Register & Verify

1. If new SKILL.md at the root level → add to hub or external_dirs
2. Run `/reset` to refresh the skills prompt index
3. Verify: `hermes skills list | grep <name>`
4. Run `kb-review` to check for ripple effects
5. Update changelog

---

## Naming Convention for KBs

- Repo name = directory name = skill name
- Use kebab-case: `hermes-skill-hq`, `skill-authoring-best-practices`
- Avoid: numbers in names, tool-alone names, session artifacts
- "hq" suffix is fine for knowledge bases — conveys authority and centrality

---

## DESCRIPTIONS.md Per Directory

Every new subdirectory needs a `DESCRIPTIONS.md` (even if empty or minimal).
Pattern:

```markdown
---
description: What this directory contains
skills:
  - file.md          # if there are skill files
when_to_use: When to look here
---
```

Without DESCRIPTIONS.md, `skills_list` shows only "(no description)" for the
directory — no signal to future agents about what it contains.

---

## Self-Registration Checklist

After building a new class-level skill:

- [ ] Root SKILL.md exists with YAML frontmatter
- [ ] DESCRIPTIONS.md exists in root and all subdirectories
- [ ] Support files (references/, templates/, scripts/) linked from SKILL.md
- [ ] Changelog entry added
- [ ] Hermes config updated (if external_dirs path)
- [ ] `/reset` run
- [ ] `hermes skills list` verified

## KB Maintenance Checklist

After moving a KB to a new install path (e.g., dev clone → ~/.hermes/kb/):

**Path normalization — verify every file:**
- [ ] SKILL.md frontmatter metadata fields (any path/location/install fields)
- [ ] README.md structure tree (use `~/.hermes/kb/` with `(skill-name)` annotation, not bare directory name)
- [ ] All guide SKILL.md files referencing KB path
- [ ] ASCII diagrams in SKILL.md (system overview, architecture diagrams)
- [ ] KB Layers table in kb-architecture/SKILL.md
- [ ] Run `grep -r "old/path" ~/.hermes/kb/` to catch any remaining references
- [ ] `git status` to confirm no untracked files were accidentally included

**README completeness:**
- [ ] Has "Installation" section with clone command + config.yaml snippet
- [ ] Has "Structure" tree showing `~/.hermes/kb/` as the root
- [ ] Has "For Hermes (How It Loads)" section referencing external_dirs
- [ ] Does NOT have bare `skill-name/` without the install path prefix

**After any KB edit:**
- [ ] Commit + push incrementally per logical change, don't batch unrelated edits
- [ ] Verify diff before committing — check for unintended files
