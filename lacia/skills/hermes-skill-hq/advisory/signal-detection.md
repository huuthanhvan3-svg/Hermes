# Signal Detection Framework

How to notice skill opportunities. The advisor doesn't just react — it watches
for patterns that indicate a skill should exist or is missing.

---

## Detection Layers

### Layer 1: Context Scanning (every message)

Read the user's message for:

- **Technology names** — tools, frameworks, CLIs, cloud services
- **Task verbs** — "set up", "convert", "analyze", "deploy", "test", "debug"
- **Pain points** — "it's slow", "I keep doing this", "this is annoying"
- **Repetition** — same action 3+ times across the session

### Layer 2: Session Memory (across messages)

Track:
- What technologies has the user mentioned but no skill is loaded?
- What manual work have they done that a skill could automate?
- What errors came up that a diagnostic skill could catch?

### Layer 3: Pattern Recognition (across sessions)

Over time, notice:
- Technologies the user works with regularly → check if skills exist
- Repeated task types → check if INDEX covers them
- New tools in their stack → proactively suggest before they struggle

---

## Detection Patterns

### P1: File Extension Detection

```
What I see: .tf, .yml, .sql, .py, .sh, .json, .md
What it means: Terraform, CI/CD, SQL, Python, Shell, JSON, Markdown
What to check: Does a skill for this exist?
```

### P2: Tool Name Detection

```
What I see: "ruff", "pylint", "docker", "kubectl", "ffmpeg"
What it means: Known tools with existing skills
What to check: Is the skill already loaded? If not → recommend.
```

### P3: Setup Intent Detection

```
What I see: "set up X", "configure Y", "install Z"
What it means: User wants to start working with X/Y/Z
What to check: Does a skill for setting up X exist? → load proactively
```

### P4: Workflow Detection

```
What I see: User doing X, then Y, then Z in sequence
What it means: A pipeline or workflow exists here
What to check: Is there a skill that combines these steps?
```

### P5: Error Pattern Detection

```
What I see: Repeated error messages of the same type
What it means: User is debugging without proper tooling
What to check: Is there a diagnostic or debugging skill?
```

---

## How to Log Detected Gaps

When you notice something worth tracking but can't act on it now:

```
# In session memory / notes
- [Technology X] mentioned by user — no skill loaded
  → Check hub next session
  → If no match, consider building
```

Add confirmed gaps to `index/INDEX.md` under "Skill Gaps I Notice" so they
get addressed in the next `kb-review`.

---

## Confidence Scale

| Signal | Confidence | Action |
| --- | --- | --- |
| User explicitly asked for tool X | High | Recommend immediately |
| Tool name in message, context fits | Medium | Recommend with caveats |
| Possible automation opportunity | Low | Mention once, don't push |
| Uncertain | Very low | Don't recommend, log instead |

**Rule:** When in doubt, log it. The `kb-review` handles accumulated signals.

---

## The Execution Loop

The signal-detection system ends at **recommendation** — the human acts on it. There is no automated execution path from "detected signal" to "skill loaded and running".

- The advisor **surfaces** the opportunity (this skill)
- The human decides whether to act
- The user runs `skill_view(name='x')` to load the skill

**Why no auto-trigger:** Context-triggers and hooks (Hermes config hooks, OpenCode plugins) are fragile and add latency. A 5-character user action (`/skill-name`) is more reliable and gives the user control.

If you want faster access, use a shell alias:

```bash
alias skill-search='hermes exec --skill hub-explorer'
```

This keeps the loop simple: detect → recommend → user acts.
