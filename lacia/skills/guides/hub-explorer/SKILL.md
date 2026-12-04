---
name: hub-explorer
description: >
  Systematic guide for exploring the Hermes hub catalog (~2043 skills).
  Covers keyword search, tag-based discovery, featured skills, source filtering,
  skill evaluation, and the hub architecture. Use when tasks don't match the KB INDEX.
compatibility: hermes
metadata:
  version: "1.2.0"
  purpose: skill-discovery
  tags: [hub, skills, discovery, search, catalog]
  hub_path: ~/.hermes/skills/.hub/index-cache/hermes-index.json
  featured_path: ~/.hermes/skills/.hub/index-cache/skills_sh_featured.json
  kb_note: >
    The KB (~/.hermes/kb/) is reference-only — do NOT work from it.
    Consult KB guides (skill-authoring-best-practices, agent-best-practices) for
    conventions. Use hub-explorer to find skills, then install the ones you need.
---

# Hub Explorer — Hermes Skills Catalog Navigation

The Hermes hub has ~2043 skills indexed locally. **Never make network calls to browse the hub.**
Always use the local cache. This skill gives you the full search toolkit.

**Hub cache locations:**

- Main catalog: `~/.hermes/skills/.hub/index-cache/hermes-index.json` (2043 skills)
- Featured: `~/.hermes/skills/.hub/index-cache/skills_sh_featured.json` (100 curated)

---

## Hub Architecture

| Source | Count | Trust level | Notes |
| :------ | :---- | :---------- | :---- |
| `official` | ~40 | Highest | Hermes-bundled, maintained |
| `github` | ~2000 | High | Community repos, transparent |
| others | ~3 | Evaluate | Unverified sources |

### Critical: Indexed vs Installed Skills

**The hub catalog (JSON) contains ~2043 skills, but most are NOT installed locally.**
A hub search returns entries from the catalog index — but `skill_view(name="X")`
loads only skills that are physically present on disk at `~/.hermes/skills/`.

**Consequence:** You may find a skill in the catalog (e.g. `python-uv` with 409 installs)
yet `skill_view(name="python-uv")` returns "Skill not found." This is expected, not an error.

**What to do instead of loading a non-installed hub skill:**

1. Extract the approach from the catalog entry's description/name
2. Execute the task directly using the tool's CLI (e.g. `uv init`, `uv add`, etc.)
3. If the tool is common enough, build a minimal skill yourself at
   `~/.hermes/skills/<category>/<tool-name>/SKILL.md`

**The hub index is a JSON array or dict with `skills`/`data` key.** Handle both:

```python
hub = json.load(open(hub_path))
skills = hub if isinstance(hub, list) else hub.get("skills", hub.get("data", []))
```

## The Two-Layer System

The KB (`~/.hermes/kb/`) and the hub serve different purposes:

| Layer | What it is | How to use it |
| :--- | :--- | :--- |
| **KB reference** | Curated guides, patterns, best practices | `skill_view` to learn conventions before working |
| **Hub installed skills** | Working tools, installed locally | `skill_view` to execute tasks |
| **Hub catalog** | 2043 community skills | Browse here, install what you need |

**Rule:** Never make the KB your working directory. Use it to learn *how*,
then use hub skills to do *what*. If a task matches a KB guide (skill-authoring,
agent-best-practices, etc.), read that guide first. Then use hub-explorer to
find and install the right tool.

---

## Core Search Script

Always use this pattern for hub searches:

```python
import json
from pathlib import Path

hub_path = Path.home() / ".hermes/skills/.hub/index-cache/hermes-index.json"
hub = json.load(open(hub_path))
skills = hub if isinstance(hub, list) else hub.get("skills", hub.get("data", []))

# === CHANGE keyword HERE ===
keyword = "docker"

matches = [
    s for s in skills
    if keyword.lower() in s.get("name", "").lower()
    or keyword.lower() in s.get("description", "").lower()
]
# Sort: official first, then alphabetical
matches.sort(key=lambda s: (s.get("source") != "official", s.get("name", "")))
for s in matches[:10]:
    print(f"[{s.get('source', '?'):22}] {s.get('name')}: {s.get('description', '')[:60]}")
```

---

## Featured Skills Search

The `skills_sh_featured.json` contains 100 curated skills from major sources
(Microsoft Azure, Anthropic, Vercel, Remotion, etc.). Check this first:

```python
feat_path = Path.home() / ".hermes/skills/.hub/index-cache/skills_sh_featured.json"
featured = json.load(open(feat_path))

keyword = "react"  # ← change this
matches = [
    s for s in featured
    if keyword.lower() in s.get("name", "").lower()
    or keyword.lower() in s.get("description", "").lower()
]
for s in matches[:5]:
    print(f"[featured] {s.get('name')}: {s.get('description', '')[:60]}")
```

**Featured sources to know:**

- `anthropics/skills` — Anthropic's official agent skills
- `microsoft/azure-skills` — Azure enterprise skills
- `vercel-labs/agent-skills` — Vercel agent best practices
- `remotion-dev/skills` — Remotion video/skills
- `vercel-labs/skills` — Vercel Labs collection

---

## Tag-Based Discovery

Find skills by their tag metadata (faster than full-text for broad categories):

```python
hub_path = Path.home() / ".hermes/skills/.hub/index-cache/hermes-index.json"
hub = json.load(open(hub_path))
skills = hub if isinstance(hub, list) else hub.get("skills", hub.get("data", []))

# Change tag here
tag = "python"
matches = [
    s for s in skills
    if tag.lower() in [t.lower() for t in s.get("tags", [])]
]
matches.sort(key=lambda s: (s.get("source") != "official", s.get("name", "")))
print(f"Found {len(matches)} skills tagged '{tag}':")
for s in matches[:10]:
    print(f"  [{s.get('source','?')}] {s.get('name')}")
```

**Common tags:** `python`, `programming`, `writing`, `code`, `testing`, `api`,
`automation`, `security`, `devops`, `data`, `language-learning`, `research`

---

## Source Filtering

Filter by specific source repository:

```python
hub_path = Path.home() / ".hermes/skills/.hub/index-cache/hermes-index.json"
hub = json.load(open(hub_path))
skills = hub if isinstance(hub, list) else hub.get("skills", hub.get("data", []))

source = "anthropics"  # or "microsoft", "vercel", etc.
matches = [s for s in skills if source in s.get("source", "").lower()]
matches.sort(key=lambda s: s.get("name", ""))
print(f"{len(matches)} skills from {source}:")
for s in matches[:15]:
    print(f"  {s.get('name')}: {s.get('description', '')[:60]}")
```

---

## Skill Evaluation Checklist

Before proposing a hub skill to the user:

- [ ] Check the name — is it descriptive?
- [ ] Read the description — does it match the user's task?
- [ ] Check the source — `official` > `github` > others
- [ ] Verify it's **installed**: `hermes skills inspect <name>` (not just in catalog)
- [ ] If not installed: extract guidance from catalog, execute directly, offer to build a local skill
- [ ] Consider alternatives in the same domain
- [ ] Check if it's compatible with Hermes (not OpenCode-only unless specified)

---

## When the Hub Has Nothing — External Marketplaces First

If a hub search returns nothing, **check external marketplaces before building
from scratch**. The full search order:

1. **Hub catalog** (~2043 skills) — already searched
2. **Featured** (100 curated) — check `skills_sh_featured.json`
3. **External marketplaces** — see below before GitHub
4. **Upstream tool** — build the skill yourself

### External Marketplace Search Order

Check these in order before giving up:

| Source | Skills | URL | Notes |
| --- | --- | --- | --- |
| **skills.sh** | 91k+ | https://skills.sh/ | Canonical directory. Everything else indexes from here. |
| **agentskill.sh** | 107k+ | https://agentskill.sh/ | Full marketplace with roles, platforms, skillsets. Has CLI install. |
| **skillsmp.com** | 1.24M+ | https://skillsmp.com/ | Largest. SOC occupation taxonomy. GitHub aggregation. |
| **ClawHub** | 64k+ | https://clawhub.ai/ | OpenClaw ecosystem. Security vetting skill (SkillScan) available. |
| **addyosmani/agent-skills** | many | https://github.com/addyosmani/agent-skills | 29k stars, production-grade engineering skills. Active. |

**After marketplaces, then try GitHub upstream.** See `marketplaces/sources.md` for the full catalog.

If nothing found anywhere, **build it yourself:**

### Step 1: Find the upstream project

- Search GitHub directly for the tool name (e.g. `markdownlint`, `ruff`, `sqlc`)
- Check if the project has a CLI or programmatic API
- Look for "Install via npm/pip/apt" instructions

### Step 2: Check if it's already installed

```bash
# Common package managers — try all of these
which <tool-name>
npm list -g <tool-name>   # Node.js
pip show <tool-name>      # Python
apt list --installed <tool-name>   # Linux
```

### Step 3: Install or confirm globally

If not installed and it's a common tool (npm/pip), install globally so it's available everywhere:

```bash
npm install -g <tool-name>
pip install <tool-name>
```

### Step 4: Build the skill

Create a minimal SKILL.md at `~/.hermes/skills/devtools/<tool-name>/SKILL.md`:

```yaml
---
name: <tool-name>
description: >
  One-line description. Trigger keywords here.
---

# <tool-name>

## Tool
Already installed globally via [upstream-project].

## Commands

### Basic usage
```bash
<tool-name> [args]
```

## Pitfalls
- [Known issue and workaround]
```

### Examples of tools built this way

| Tool | Upstream | Why no hub skill |
| :--- | :------- | :--------------- |
| `markdownlint-cli2` | DavidAnson/markdownlint | Niche dev tool, easy to wrap |

**Rule:** Check hub first. If nothing, check upstream. Build the skill. Publish it to hub later if it earns users.

## Loading / Installing a Hub Skill

After evaluation, propose to the user. If they agree:

```bash
# Check if it's already installed (will say "not found" for catalog-only skills)
hermes skills inspect <skill-name>

# Install — places in quarantine, security scan, interactive confirmation
echo "y" | hermes skills install <skill-name>
```

**Important:** Most hub catalog entries are NOT installed. If `hermes skills inspect`
returns "not found", the skill exists only in the catalog index. Proceed by:

1. Extracting guidance from the catalog entry
2. Executing the task directly with the tool's CLI
3. Optionally building a local skill to capture the workflow

**The scan CAUTION verdict** with `exfiltration`/`execution` flags is expected for
community skills that touch filesystems or env vars. These are false positives for
trusted sources (e.g. `CLAUDECODE` env filtering in `anthropics/skills` is a
*security feature*, not a risk). Proceed with install if the source is trusted.

---

## Proposing Hub Skills to User

Template:

```
I searched the hub for "[keyword]" and found [N] matches.
Top recommendation: `[skill-name]` [official/featured]

What it does: [description]
Why: [reason it fits this task]

Alternatives: [other-matching-skills]
Install? y/N
```

---

## Common Search Examples

| Task keyword | What to find |
| :----------- | :----------- |
| `python` | Python dev, debugging, testing skills |
| `docker` | Container best practices, deployment |
| `api` | REST API design, endpoints, GraphQL |
| `security` | Auth, secrets scanning, hardening |
| `testing` | TDD, unit tests, integration tests |
| `database` | SQL, Postgres, migrations |
| `react` | React best practices, frontend design |
| `cli` | Command-line tools, shell scripting |
| `git` | Git workflows, branching strategies |
| `cloud` | AWS, Azure, GCP deployment |
| `data` | Data analysis, pandas, pipelines |
| `video` | Video processing, FFmpeg |
| `audio` | Audio processing, transcription |
| `automation` | Workflow automation, bots |
| `writing` | Content writing, copywriting |

---

## Discovery Patterns

### Pattern 1: Task-to-Keyword Mapping

Map the user's task to 1-2 keywords, then search:

```
User: "Set up CI/CD pipeline"
Keywords: "ci", "cd", "pipeline", "github actions"
```

### Pattern 2: Category Expansion

When INDEX has a skill but you want to find related ones:

```
INDEX has: github-pr-workflow
Hub for: "github", "pull-request", "code-review", "git"
```

### Pattern 3: Stack-Based Discovery

Given the user's tech stack, discover related skills:

```
User is working with: Kubernetes, Python, PostgreSQL
Search: "kubernetes", "python", "database"
→ kubernetes-best-practices, python-development, postgres-migrations
```

---

## After Hub Search

If you found relevant skills:

1. Propose the top match to the user
2. If accepted, install or load the skill
3. Follow the skill's instructions

If nothing relevant was found:

1. Tell the user what you searched for
2. Offer to create a new skill documenting the approach
3. Document the failed search in `index/INDEX.md` as "no skill found: [task category]"
