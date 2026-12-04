# Task → Skill Recommendation Index

The Navigator's primary lookup. For each entry:

- **Best skill** — primary recommendation, load with `skill_view(name)`
- **Why** — what it gives you that general tools don't
- **Alternatives** — other skills in the same domain

Can't find something? Check `marketplaces/sources.md` for external skill sources
before building from scratch.

---

## Markdown / Documentation

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Lint or format markdown (GFM) | `markdown-formatter` | DavidAnson/markdownlint-cli2, auto-fix, single tool. | — |
| Edit PDF text, typos, or titles | `nano-pdf` | CLI-only, no GUI needed. | `ocr-and-documents` |
| OCR scanned documents | `ocr-and-documents` | Extract text from PDFs and images. | — |
| Write or export design token spec files | `design-md` | Google's DESIGN.md token spec format. | — |

## Code Review & Quality

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Review code changes (git diff → inline comments) | `github-code-review` | Uses `gh` CLI, posts comments to PRs, checks security/quality gates. | `requesting-code-review` |
| Pre-commit security + quality scan | `requesting-code-review` | Runs before every commit: secrets scan, lint, type check. | `github-code-review` |
| Inspect codebase size/languages | `codebase-inspection` | pygount for LOC counts and language ratios. | — |
| Find and fix bugs / investigate failures | `systematic-debugging` | Structured approach: isolate, hypothesize, test, iterate. | `spike` |
| Throwaway experiment before building | `spike` | Validates ideas fast without polluting main codebase. | — |

## Planning & Workflow

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Write implementation plan (tasks + paths) | `writing-plans` | Bite-sized tasks, actionable steps, path-based ordering. | `plan` |
| Plan mode (write-only, no execution) | `plan` | Creates `.hermes/plans/`, no tool calls. | `writing-plans` |
| Kanban-style task orchestration | `kanban-orchestrator` | Decomposition playbook + specialist-roster conventions. | `kanban-worker` |
| Multi-agent parallel workstreams | `subagent-driven-development` | 2-stage review, orchestrator + leaf agents, bounded depth. | `autonomous-ai-agents` |

## Testing

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Test-driven development (write test first) | `test-driven-development` | Write failing test → implement → verify. Red/Green/Refactor cycle. | — |
| Exploratory QA of web apps | `dogfood` | Systematic browser-based QA testing. | `browser` tools |

## MLOps / AI

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Serve LLMs with vLLM (high throughput) | `serving-llms-vllm` | PagedAttention, tensor parallelism, openai-compatible endpoint. | `llama-cpp` |
| GGUF quantization (llama.cpp) | `gguf-quantization` | Quantize to GGUF format, tool selection, model discovery. | `llama-cpp` |
| Local GGUF inference + model discovery | `llama-cpp` | llama.cpp local inference, HF Hub model search. | `gguf-quantization` |
| Fine-tune with Unsloth (2-5x faster) | `unsloth` | Drop-in LoRA fine-tuning, 2-5x speedup. | `peft-fine-tuning`, `axolotl` |
| Parameter-efficient fine-tuning (LoRA, QLoRA) | `peft-fine-tuning` | PEFT library + LoRA/QLoRA. | `unsloth`, `axolotl` |
| Fine-tune with Axolotl YAML config | `axolotl` | Comprehensive fine-tuning framework, many dataset formats. | `peft-fine-tuning`, `unsloth` |
| RL fine-tuning (GRPO/DPO/PPO) | `grpo-rl-training` | TRL-based reinforcement learning training. | `fine-tuning-with-trl` |
| Fine-tune with TRL reinforcement learning | `fine-tuning-with-trl` | TRL library RL training. | `grpo-rl-training` |
| Evaluate LLMs (60+ academic benchmarks) | `evaluating-llms-harness` | lm-eval harness, MMLU, HumanEval, etc. | — |
| Control structured LLM output (JSON/grammars) | `outlines` | Guarantees valid output structure. | `guidance` |
| Remove refusal behaviors from open-weight LLMs | `obliteratus` | Surgical model editing. | — |
| Stable Diffusion image generation | `stable-diffusion-image-generation` | Text-to-image with SD. | `comfyui`, `pixel-art` |
| Generate images/video/audio with ComfyUI | `comfyui` | Node-based generative AI workflow. | `stable-diffusion-image-generation` |
| Image segmentation (zero-shot) | `segment-anything-model` | SAM foundation model. | — |
| CLIP vision-language model | `clip` | Image-text similarity, zero-shot classification. | — |
| Speech recognition (Whisper) | `whisper` | OpenAI Whisper: transcription, translation, timestamps. | — |
| Audio generation (MusicGen, AudioCraft) | `audiocraft-audio-generation` | Text-to-music with AudioCraft. | `heartmula` |
| Log ML experiments to W&B | `weights-and-biases` | Experiment tracking, sweeps, model registry. | — |
| DSPy declarative AI programming | `dspy` | Compose modules, optimize prompts. | — |
| GPU cloud (Modal serverless) | `modal-serverless-gpu` | Serverless GPU workloads. | — |

## GitHub

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Authenticate `gh` CLI | `github-auth` | Sets up token, SSO, git config. | — |
| Full PR lifecycle (branch → merge) | `github-pr-workflow` | Branch, commit, push, PR, review, squash. | `github-code-review` |
| Manage GitHub issues | `github-issues` | Create, triage, label, close issues. | `linear` |
| Manage repositories (clone, fork, config) | `github-repo-management` | Repository operations. | — |
| Review PR code changes | `github-code-review` | Inline comments on diffs. | `github-pr-workflow` |

## Research

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Search arXiv papers | `arxiv` | Query by keyword/author/abstract. | — |
| Query Polymarket prediction markets | `polymarket` | Markets, prices, orderbooks, history. | — |
| Monitor blogs and RSS feeds | `blogwatcher` | Automated feed checking. | — |
| Query Karpathy's LLM Wiki | `llm-wiki` | Interlinked markdown KB of LLM knowledge. | — |
| Monitor AI news / context files best practices | `find-ai-context-best-practices` | Research best practices for context files. | — |

## Creative / Design

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Generate ASCII art | `ascii-art` | pyfiglet, cowsay, figlet fonts. | — |
| ASCII art video production pipeline | `ascii-video` | Any format → ASCII video. | — |
| Hand-drawn style diagrams (Excalidraw JSON) | `excalidraw` | Excalidraw JSON output. | `architecture-diagram` |
| Architecture/cloud diagrams (dark SVG HTML) | `architecture-diagram` | Dark-themed SVG diagrams. | `excalidraw` |
| Pixel art from images | `pixel-art` | Retro pixel art with palette options. | — |
| Comic book creator | `baoyu-comic` | Multiple art styles. | — |
| Professional infographics | `baoyu-infographic` | 21 layout types. | — |
| Interactive p5.js visuals | `p5js` | Creative coding, generative art. | — |
| Math/animation video (Manim) | `manim-video` | Mathematical animations. | — |
| Design one-off HTML artifacts | `claude-design` | Landing pages, decks, prototypes. | — |
| Songwriting + AI music prompts | `songwriting-and-ai-music` | Suno AI prompts, lyrics. | — |
| Humanize text (strip AI-isms) | `humanizer` | Remove AI patterns, add real voice. | — |

## Data Science / Notebooks

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Live Jupyter kernel (stateful Python) | `jupyter-live-kernel` | Pandas, matplotlib, iterative analysis. | `execute_code` |

## Email

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| IMAP/SMTP email from terminal | `himalaya` | Read, send, search emails. | `google-workspace` |

## Gaming

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Host modded Minecraft servers | `minecraft-modpack-server` | CurseForge, Modrinth modpacks. | — |
| Play Pokemon games (headless emulation) | `pokemon-player` | Autonomous gameplay. | — |

## Smart Home

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Control Philips Hue lights | `openhue` | Lights, scenes, rooms via OpenHue CLI. | — |

## Maps / Geospatial

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Geocode, routing, POIs, timezones | `maps` | OSM-based, no API key needed. | `google-workspace` |

## DevOps / Scheduling

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Webhook subscriptions for agent runs | `webhook-subscriptions` | Event-driven agent triggers. | — |
| PikaOS cron maintenance | `pikaos-cron-maintenance` | Scheduled system maintenance. | — |

## Productivity / Business

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| Airtable REST API (records CRUD) | `airtable` | curl-based, no SDK. | `notion` |
| Notion API (pages, databases) | `notion` | Create/manage pages and databases. | `airtable` |
| Linear issues, projects, teams | `linear` | GraphQL API for Linear. | `github-issues` |
| Gmail, Calendar, Drive, Sheets | `google-workspace` | Full Google workspace API. | `himalaya` |

## X / Twitter

| Task | Best Skill | Why | Alternatives |
| :--- | :--------- | :-- | :----------- |
| X/Twitter via x-cli | `xitter` | Terminal client. | `xurl` (official API CLI) |

---

## Quick Decision Tree

```
Is it about writing or formatting markdown?
  → markdown-formatter (hub official)
Is it about code quality / review?
  → github-code-review or requesting-code-review
Is it about ML model training / serving?
  → Check MLOps section above
Is it about GitHub workflow?
  → github-pr-workflow or github-auth
Is it a research task?
  → arxiv, llm-wiki, or polymarket
Is it creative / generative?
  → excalidraw, ascii-art, comfyui, pixel-art
Is it about email?
  → himalaya
Is it about data / notebooks?
  → jupyter-live-kernel
Is it a quick experiment?
  → spike
Is it about planning?
  → writing-plans or plan
Is the task not covered here?
  → Check marketplaces/sources.md, then hub-explorer
```

---

## Skill Gaps I Notice

Log opportunities here when you find them. Review and address during `kb-review`.

| Date | Gap | Status |
| :--- | :--- | :----- |
| — | — | — |

---

## HQ Maintenance

| Skill | When to use |
| :---- | :---------- |
| `kb-review` | Periodic health check — find stale entries, update this index |
| `hermes-skill-hq` | Start here for any new task — it's the entry point |

After editing any HQ file, run `/reset` to refresh the skills prompt index.
