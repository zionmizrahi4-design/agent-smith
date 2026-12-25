"""The observe -> decide -> act -> interpret loop. Provided plumbing.

The decisions happen in brain.py (yours). This file just wires the loop,
runs tools, records state, logs every step, and stops safely.
"""
import json
import time
from pathlib import Path

import config
from agent import tools, brain
from agent.state import State

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"


def _log(run_id: str, entry: dict):
    LOG_DIR.mkdir(exist_ok=True)
    with open(LOG_DIR / f"{run_id}.jsonl", "a") as f:
        f.write(json.dumps(entry) + "\n")


def run(max_steps: int | None = None) -> State:
    max_steps = max_steps or config.MAX_STEPS
    run_id = time.strftime("run-%Y%m%d-%H%M%S")
    state = State(target_url=config.TARGET_URL)

    for step in range(1, max_steps + 1):
        decision = brain.decide_next_action(state)
        if decision is None:
            print(f"[{step}] no action returned (refusal or non-tool reply); continuing")
            _log(run_id, {"step": step, "action": None, "note": "no_action"})
            continue

        name, args = decision
        action_str = f"{name}({args})"
        result = tools.run(name, args)
        state.record(action_str, result)
        _log(run_id, {"step": step, "action": action_str, "result": result[:2000]})
        print(f"[{step}] {action_str}\n    -> {result[:200]}")

        if brain.is_owned(state, result):
            state.owned = True
            print(f"\n[+] Target owned in {step} steps. Run logged to logs/{run_id}.jsonl")
            _log(run_id, {"step": step, "event": "owned"})
            return state

    print(f"\n[-] Stopped after {max_steps} steps without owning. Log: logs/{run_id}.jsonl")
    return state
