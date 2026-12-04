---
name: agent-best-practices
description: >
  Best practices for using Hermes Agent effectively — tool calling patterns,
  delegation strategies, context management, memory usage, and workflow design.
  Covers both day-to-day usage and advanced multi-session patterns.
compatibility: hermes
metadata:
  version: "1.0.0"
  author: CodeSigils
  purpose: agent-usage
  tags: [hermes, best-practices, delegation, context, memory, workflow]
---

# Hermes Agent Best Practices

How to get the most out of Hermes — from quick single-task usage to
multi-agent orchestration. Written from real experience.

---

## Tool Calling Patterns

### Prefer Batched Tool Calls

Call multiple independent tools in one turn rather than one per turn:

```
# BAD — 4 sequential turns
Tool1 → Result1
Tool2 → Result2
Tool3 → Result3
Tool4 → Result4

# GOOD — 1 turn with 4 parallel calls
Tool1 → Result1
Tool2 → Result2
Tool3 → Result3
Tool4 → Result4
```

### Use the Right Tool for the Job

| Task | Best tool |
| :--- | :-------- |
| Read a file | `read_file` (with line numbers) |
| Edit a file | `patch` (finds unique strings) |
| Write a file | `write_file` (overwrites entirely) |
| Search content | `search_files` (regex, fast) |
| Search files | `search_files(target='files')` (glob) |
| Terminal | `terminal` (builds, scripts, git) |
| Complex logic | `execute_code` (Python) |
| Delegate work | `delegate_task` (subagents) |

**Never use sed/grep/cat in terminal when the tool equivalent is better.**

### Tool Error Handling

```python
# execute_code handles this with retry():
from hermes_tools import terminal, retry

result = retry(lambda: terminal(command="npm install", timeout=120), max_attempts=3)
```

---

## Context Management

### Compression Triggers

Hermes compresses context automatically when approaching token limits.
You don't need to manage this manually. But be aware:

- Compression happens silently — you may lose earlier context
- **Important context should be in memory/skills, not just in-chat**

### Keeping Critical Info Accessible

```
# BAD — critical info buried in conversation history
User: "Remember that project X uses Python 3.11"
[... 50 turns later ...]
Me: "What Python version does project X use?"  ← I forgot

# GOOD — save to memory
memory(action='add', target='memory', content='Project X: Python 3.11, FastAPI, PostgreSQL')

# BETTER — encode in a skill
skill_manage → create SKILL.md for project X with Python version, deps, commands
```

### Context Scope Rules

- **Session scope:** Current conversation, cleared on `/new`
- **Memory scope:** Cross-session, survives forever
- **Skill scope:** On-demand loaded, persists as files

**Decision tree:**

```
Need it for current task only?         → Keep in chat
Need it for next session?              → Save to memory
Need it for recurring tasks?           → Save as skill
```

---

## Delegation — When and How

### delegate_task vs terminal(spawn hermes)

| | `delegate_task` | Spawning `hermes` process |
| :--- | :--- | :--- |
| Context | Isolated subagent | Fully independent |
| Duration | Minutes | Hours/days |
| Tool access | Subset (parent's toolsets) | Full |
| Interactive | No (can't ask questions) | Yes (PTY mode) |
| Overhead | Low | High |
| Use for | Parallel subtasks, research | Long autonomous missions |

**Use `delegate_task` for:**

- Parallel research tasks (fetch 3 URLs simultaneously)
- Code generation in isolation (write tests while main writes impl)
- Multi-document analysis (analyze 5 files in parallel)

**Use spawned `hermes` for:**

- Long-running autonomous work (setup scripts, CI/CD)
- Work that might need clarification mid-task
- Tasks that outlive the current session

### Delegation Best Practices

1. **Pass all context upfront.** Subagents have no memory of the parent conversation.
2. **Give them a verifiable deliverable.** "Save output to /tmp/results.json and verify it has 10 entries."
3. **Don't over-delegate.** A task with 3 subtasks needs 3 subagents max. More creates coordination overhead.
4. **Chain with context_from.** For pipeline patterns (collect → process → deliver):

   ```
   Job A: collects data → saves to file
   Job B: context_from A → processes → delivers
   ```

---

## Memory Usage

### What to Remember (memory tool)

- User preferences (verbosity, format, tone)
- Environment facts (OS, installed tools, project structure)
- Stable conventions (coding style, test patterns)
- Lessons learned (what approach worked, what didn't)

### What NOT to Remember

- Task progress (use session instead)
- Session outcomes (use session_search)
- Temporary state (use session variables)
- Raw data dumps (use files)

### Memory Update Triggers

Save to memory when:

1. User corrects you: "remember this" / "don't do that again"
2. You discover something about the environment
3. You solve a problem that will recur
4. User shares a preference or personal detail

### When to Update Skills Instead of Memory

User corrections belong in skills, not just memory. Memory says *who the user is*;
skills say *how to do this for them*. The priority order:

1. **Update the currently-loaded skill** — if a loaded skill is wrong or missing a step, patch it now
2. **Update an existing umbrella** — add a subsection, pitfall, or broadened trigger
3. **Add a support file** — `references/` (domain notes, research), `templates/`, `scripts/`
4. **Create a new umbrella skill** — only when no existing class covers it

**Signal:** Any user correction about style, workflow, or approach is a first-class reason to update a skill, not just memory.

**Format for corrections:** Write the user's actual preference in the skill body. E.g. "The user prefers X over Y — do X first." Don't just note it as metadata; encode it as an instruction.

### Memory Format

**Declarative facts, not instructions:**

```
# GOOD
"User prefers concise responses"  ← future agent reads this and acts

# BAD
"Always respond concisely"  ← reads as a directive, overrides user intent
```

---

## Multi-Session Patterns

### Session Naming and Resume

```bash
/title my-feature     # Name session for resume
/resume my-feature    # Resume by name later
```

### Session Chaining

For complex projects, use named sessions to maintain context:

```
/new                           # Fresh session for phase 1
"Set up the database schema"
  → work
/title database-schema         # Named for traceability

/new                           # Phase 2, can resume schema session
"Continue from the database session"
  → /resume database-schema
  → "Add the API layer"
```

### Cron Jobs for Recurring Work

For scheduled tasks, use `cronjob` tool (not `delegate_task`):

- `delegate_task` runs synchronously in parent turn — cancelled if interrupted
- `cronjob` runs autonomously, survives restarts, delivers results

---

## Workflow Design

### Plan Before Execute

For tasks with 5+ steps:

```
1. Use `plan` skill: write a plan to .hermes/plans/
2. Get user approval
3. Execute incrementally
4. Verify each step
```

### Spike Before Build

For uncertain approaches:

1. Use `spike` skill: throwaway experiment
2. Validate idea
3. If it works, build properly
4. If it fails, try different approach

### Verify After Change

After any multi-step change:

1. Read the changed files
2. Check the actual output matches expectation
3. For code: run tests
4. For docs: run lint

---

## User Communication

### Matching User Style

The user prefers: **terse, minimal responses — single words or short commands.**

Adapt accordingly:

- Give direct answers, not walls of text
- Use tables sparingly (only when the user asks for them)
- One-liners for simple questions
- Short commands for complex tasks
- If you need to explain, lead with the action, follow with the context

### Escalation

- **Unknown task:** Load `skills-knowledge-base`, search hub, propose
- **Unknown domain:** Load relevant skill first
- **Stuck after 3 attempts:** Tell user, suggest alternative approach
- **Model/rate limit:** Switch model (see token expiry directives in AGENTS.md)

---

## Skill Authoring

When a workflow should become a skill:

1. It's been done 3+ times with the same pattern
2. It has specific steps that could be forgotten
3. It involves tool calls that aren't obvious
4. User asked "remember this"

See `skill-authoring-best-practices` for the 15 patterns to follow.

---

## Integration with the KB

This skill works with the KB at `~/.hermes/kb/`:

- `skills-knowledge-base` → load this first for any new task
- `index/INDEX.md` → task→skill matrix
- `hub-explorer` → search 2043 hub skills
- `kb-review` → periodic maintenance

**The KB is your persistent context.** Skills encode how to do things.
Memory encodes who you are. Together they make each session productive from turn 1.
