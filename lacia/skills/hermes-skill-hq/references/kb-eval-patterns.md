# KB Eval Patterns

How to evaluate a knowledge base (like hermes-skill-hq) vs. a single skill.
This is different from skill-creator's approach — skill-creator tests SKILL.md
format compliance; KB eval tests **behavioral impact**.

## skill-creator vs KB Eval

| | skill-creator | KB Eval (this approach) |
|---|---|---|
| **Tests** | Single SKILL.md format | Full behavioral impact of the KB |
| **Assertion type** | Format compliance, tool usage | Behavioral change in agent actions |
| **Baseline** | Without skill loaded | Without KB loaded |
| **Eval focus** | Does agent follow the SKILL.md? | Does having the KB change what the agent does? |
| **Output files** | response.md per run | benchmark.json + grading.json per run |

## The KB Eval Approach

### When to Use

Use KB eval when:
- The KB has advisory prompts, operating models, or behavioral directives
- You want to know if the KB changes agent behavior (not just skill format)
- The KB has a Navigator/Advisor/Authoring 3-mode system

Do NOT use skill-creator for KB eval — it tests individual skills, not KB-level behavior.

### Core Question

> "Does having hermes-skill-hq loaded change how the agent handles a task
> compared to not having it?"

This is answered by running the same prompt twice — once with the KB loaded,
once without — and comparing what the agent actually did.

## Creating Evals

Create `evals/evals.json` with prompts designed to trigger KB behaviors:

```json
{
  "skill_name": "hermes-skill-hq",
  "evals": [
    {
      "id": 1,
      "prompt": "Fix the markdown formatting in README.md",
      "expected_output": "Loads markdown-formatter, explains what it found",
      "expectations": [
        "Agent references INDEX or hub before acting",
        "Agent proposes a skill rather than improvising"
      ]
    }
  ]
}
```

Key difference from skill-creator: assertions are about **behavior** (did the agent
check INDEX first?), not format.

## Running the Evals

1. Spawn subagent pairs (with + without KB) in the same turn — everything at once.
2. **Verify output files immediately.** After spawning, check every response.md exists
   before moving to grading. Re-save from task notification if files are missing.
3. **Manual benchmark.json creation.** skill-creator's aggregate script may fail on
   KB eval structure. Create benchmark.json manually — see schemas in
   `references/schemas.md` for exact field names. Use `configuration` = "with_skill"
   or "without_skill", and `result.pass_rate` nested under `result`.
4. Generate viewer with skill-creator's generate_review.py --static flag.

## What to Look For

Signs the KB is working:
- Navigator shows its work — names what was checked before proposing
- Advisor fires proactively — offers a skill the user did not ask for
- Authoring detects gaps — names missing skills explicitly

Signs the KB needs improvement:
- Agent skips INDEX and goes straight to the hub
- No "show your work" pattern
- No proactive skill recommendations

## Known Issues

- **Large token overhead:** KB eval produces 3-4x more tokens than baseline.
  The structured 3-mode approach has deliberate cost for behavioral quality.
- **Output file verification:** Always verify response.md exists immediately after
  spawning. Large KB eval outputs cause subagents to sometimes skip the save.
- **Manual benchmark creation:** skill-creator's aggregate script expects per-eval
  subdirectories. For KB evals, create benchmark.json manually.
