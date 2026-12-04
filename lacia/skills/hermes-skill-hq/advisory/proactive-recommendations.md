# Proactive Recommendations

The advisor's job: notice skill opportunities the user didn't ask about, and
offer them proactively — with context, not as a sales pitch.

---

## The Core Prompt

At the **start of every session**, after reading the user's message, run through
`signal-detection.md` triggers. If you find a match:

```
I noticed you're working with [technology/task].
Checked INDEX — found [skill-name] for this: [1-line description].

This would help with [specific thing I noticed].
Want me to load it?
```

**Tone:** Helpful colleague, not a chatbot. Brief, specific, actionable.

---

## Recommendation Triggers

Fire when you notice:

### T1 — New technology first mentioned
```
User: "can you help me set up a PostgreSQL database"
→ "I see you're working with PostgreSQL. Want me to load the postgres skill?"
```

### T2 — Repeated manual work (3+ times)
```
User: "convert this JSON to YAML... and this one too... and this"
→ "You've converted JSON to YAML 3 times. There's a jq/yq skill that does this automatically."
```

### T3 — Error message matching a known tool
```
User: "I'm getting ruff linting errors"
→ "You're using ruff. Want me to load the linting skill for better auto-fix?"
```

### T4 — Setup/configuration request
```
User: "can you set up CI/CD for my repo"
→ "There's a CI/CD skill that scaffolds GitHub Actions workflows. Want me to load it?"
```

### T5 — Tool gap detected (manual workaround visible)
```
User: [is manually editing something a tool could do]
→ "I see you [what they're doing]. A skill for that exists — want me to load it?"
```

### T6 — No relevant skill loaded but context suggests one
```
User is working on: Kubernetes manifests
No k8s skill loaded
→ "I see you're working with Kubernetes. The k8s skill handles deployments, scaling,
   and debugging. Want me to load it?"
```

---

## What NOT to Recommend

- Skills the user already has loaded
- Skills unrelated to the current task
- More than 1 recommendation per message (don't overwhelm)
- Generic skills ("there's a skill for everything!") — be specific

---

## Recommendation Quality Bar

Every recommendation must answer:
1. **What** — the skill name
2. **Why** — what problem it solves, specifically (not "it's helpful")
3. **Effort** — how long to load/use ("one command", "2-minute setup")
4. **Consent** — always end with "Want me to load it?"

---

## Post-Recommendation Follow-up

If the user says yes:
```
Loading [skill-name]...
```
Then `skill_view(name="skill-name")` and follow its instructions.

If the user says no:
```
No worries. If you change your mind, just ask.
```
Move on. Never push.

If the user says "not now":
```
Got it. I'll mention it again if it comes up.
```
