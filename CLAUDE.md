# CLAUDE.md — project context for Claude Code

## What this project is
An autonomous offensive-security agent. Given an **authorized** target it owns,
it enumerates the target, reasons about weaknesses, picks an action, runs it,
reads the result, and loops — toward command execution. Long-term aim: an agent
that **learns from its own failed attempts** and improves, evaluated rigorously
against a non-learning baseline.

This is a portfolio project for an ML/AI engineer job search. The owner is a math
student with SOC experience, rusty coding, strong math. Mathematical rigor and
honest evaluation matter more than flashy features.

## Hard boundaries (never cross)
- **Authorized / self-owned targets only.** The local DVWA container, or systems
  with explicit written permission. Never the open internet.
- **No deployable weapon.** The agent orchestrates known techniques against a lab;
  it does not create novel or functional malware.
- Tools are locked to localhost in code — keep it that way.

## Working conventions (important)
- **The owner writes the CORE by hand: `agent/brain.py`** (the decision logic and,
  later, memory/learning). Do NOT implement the core for them — explain, review,
  suggest, and let them write it. This is deliberate: it's their learning and
  their interview defense.
- **Claude may write/own the PLUMBING**: LLM client, tool wrappers, loop wiring,
  config, logging, tests.
- **Don't reveal the target's identity to the agent.** Feed it only observations
  (HTTP responses, command output), never "this is DVWA" — otherwise it recalls a
  memorized walkthrough instead of reasoning. This protects the research validity.
- Keep any paid API spend capped; default model is a free tier (see below).

## Locked decisions
- **Target:** DVWA (Docker, localhost). v0.1 win = get a shell via command
  injection at security level "low".
- **Agent brain:** a general open model via **OpenRouter free tier**
  (`MODEL=openrouter/free`). OpenAI-compatible; model-agnostic — swapping is one
  line in `.env`. Not run locally (owner's GPU is only 4GB VRAM).
- **WhiteRabbitNeo** (offsec model) is a free *tutor* on its website, and a possible
  paid/host fallback brain later — not the default (memorization + tool-use concerns).
- **Env:** WSL2 / Ubuntu + VS Code + Docker + Git. Same setup mirrored on a strong
  Windows PC (weekdays, via WSL2) and an 8GB Ubuntu laptop (everywhere).

## Current status
Scaffold complete and smoke-tested. v0.1 is NOT done: the loop has not yet been
run against a live DVWA, the owner has not yet exploited DVWA by hand, and
`brain.py` is only a baseline stub. Next milestone: own DVWA by hand, then get the
agent to do it autonomously.

## Repo layout
- `agent/llm.py`    plumbing — LLM client (OpenRouter)
- `agent/tools.py`  plumbing — http_get / http_post, localhost-only
- `agent/state.py`  plumbing — what the agent knows so far
- `agent/loop.py`   plumbing — observe→decide→act→interpret + logging
- `agent/brain.py`  **CORE, owner writes** — decide_next_action + is_owned
- `targets/docker-compose.yml`  DVWA, 127.0.0.1 only
- `run.py`          entry point
- `tests/`          pytest smoke tests
- `logs/`           per-run .jsonl (evaluation data)

## Roadmap (phases)
0. v0.1 — own one DVWA target autonomously.
1. Breadth — several targets + fixed-script baseline (makes it measurable).
2. Learning core — memory + action-selection (bandits/search/RL); beat baseline.
3. Platform — queue, DB, dashboard, parallel runs.
4. Governance — scope enforcement, audit log, ATT&CK reporting.
5. Benchmark + technical report.

## Commands
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env            # add a free OpenRouter key
docker compose -f targets/docker-compose.yml up -d
python run.py
python -m pytest tests/ -q
```
