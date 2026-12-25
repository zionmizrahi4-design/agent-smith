# AI Pentest Agent

An autonomous offensive-security agent. Given an **authorized** target it owns,
it enumerates the target, reasons about weaknesses, picks an action, runs it,
reads the result, and loops — toward getting command execution.

> ⚠️ **Authorized targets only.** This agent is for a lab you own (e.g. the local
> DVWA container in `targets/`) or systems you have explicit written permission
> to test. Nothing here is to be pointed at the open internet.

v0.1 goal: autonomously get a shell on local DVWA via command injection (security = low).

## What you write vs. what's provided

- **You write (the core):** `agent/brain.py` — how the agent *decides* the next
  action, and later the memory/learning that makes it improve. This is the part
  you defend in interviews. Grow it yourself.
- **Provided plumbing:** the LLM client, tool wrappers, the loop wiring, logging,
  and the DVWA target. Read it, change it, but it's not the intellectual core.

## Setup (inside WSL2 / Ubuntu)

```bash
# 1. Python env
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. Model config — free, no cost
cp .env.example .env
#   then open .env and paste a free OpenRouter key:
#   https://openrouter.ai/settings/keys   (model defaults to openrouter/free)

# 3. Start the target (isolated to localhost)
docker compose -f targets/docker-compose.yml up -d
#   open http://127.0.0.1:8080  -> set DVWA Security to "low"

# 4. Run
python run.py
```

## Cost

Defaults to OpenRouter's free tier (`openrouter/free`) — $0 within rate limits.
Set a spend cap on your key so you can never be surprised.

## Layout

```
agent/
  llm.py     provided  OpenAI-compatible client (points at OpenRouter)
  tools.py   provided  HTTP tools the agent can call against the target
  state.py   provided  what the agent knows so far (grow as needed)
  loop.py    provided  observe -> decide -> act -> interpret loop
  brain.py   YOURS     how the next action is chosen  <-- the project
run.py       provided  entry point
targets/     provided  DVWA docker-compose (localhost only)
logs/                  every run is logged here (your evaluation data)
```
