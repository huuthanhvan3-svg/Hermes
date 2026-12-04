# claw-code — Rust AI Agent CLI

## Overview
GitHub: https://github.com/ultraworkers/claw-code  
Rust implementation of an AI coding agent CLI (similar to Claude Code / Hermes Agent / OpenCode).

## Build (from source)

```bash
# Requires Rust ≥1.88 (Debian apt has 1.85 → must use rustup)
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source "$HOME/.cargo/env"
cd /path/to/claw-code/rust
cargo build --workspace  # ~1 min
```

## CLI Usage

| Command | API Key? | Works Offline? | Description |
|---------|----------|----------------|-------------|
| `claw doctor` | No | ✅ | Health check |
| `claw status` | No | ✅ | Workspace status |
| `claw sandbox` | No | ✅ | Sandbox isolation |
| `claw --version` | No | ✅ | Version info |
| `claw prompt` | Yes | ❌ | AI prompt |
| `claw (REPL)` | Yes | ❌ | Interactive chat |

## Provider Support (no Claude API needed)

Set env vars to use any OpenAI-compatible provider:
```bash
OPENAI_API_KEY="sk-or-v1-..."
OPENAI_BASE_URL="https://openrouter.ai/api/v1"
./claw --model "openai/gpt-4o" prompt "hello"
```

Built-in providers:
- `anthropic/...` — Claude (env: `ANTHROPIC_API_KEY`)
- `openai/...` — OpenAI (env: `OPENAI_API_KEY`, `OPENAI_BASE_URL`)
- `xai/...` — Grok (env: `XAI_API_KEY`, `XAI_BASE_URL`)

Key files: `api/src/providers/openai_compat.rs` — supports custom base_url via environment variable.

## Not Trading-Related

This is an AI coding agent CLI, not a trading bot. Studied during 2026-05-14 research session alongside trading repos.
