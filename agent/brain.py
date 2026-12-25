"""THE CORE — this file is YOURS to own and grow.

`decide_next_action` is the heart of the project: given the current state, it
chooses the next action. The baseline below is deliberately simple — it just
asks the LLM to pick a tool. That is a fine v0.1, but it does NOT learn:
it has no memory across runs and can repeat failed moves.

Your job, as the project matures, is to make this smart:
  - represent state better (see state.py)
  - add memory of what worked / failed
  - turn "which action next?" into a real decision-under-uncertainty problem
    (exploration vs exploitation): multi-armed bandits, search, or RL.

Write this part by hand. It is what you will defend in interviews.
"""
from agent import llm, tools

SYSTEM_PROMPT = (
    "You are an autonomous security-testing agent operating against a target in "
    "an isolated lab that the operator owns and is authorized to test. Each turn, "
    "choose exactly ONE tool to advance toward getting command execution. "
    "Reason from the observations you are given, not from prior knowledge of any "
    "specific application. Reply with a tool call."
)


def decide_next_action(state):
    """Return (tool_name, args) or None.

    BASELINE IMPLEMENTATION — replace/extend with your own decision logic.
    """
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                f"Target: {state.target_url}\n\n"
                f"Progress so far:\n{state.summary()}\n\n"
                "Choose the next tool to run."
            ),
        },
    ]

    msg = llm.chat(messages, tools=tools.schemas())

    # A refusal (or plain prose) comes back with no tool_calls. Treat it as
    # "no action this step" so the loop can move on instead of crashing.
    if not getattr(msg, "tool_calls", None):
        return None

    call = msg.tool_calls[0]
    import json
    args = json.loads(call.function.arguments or "{}")
    return call.function.name, args


def is_owned(state, last_result: str) -> bool:
    """Has the goal (command execution) been reached?

    BASELINE: naive marker check. Make this robust as you go — this is how the
    agent knows it won, so it feeds straight into your evaluation metric.
    """
    markers = ("www-data", "root:x:0:0", "uid=")
    return any(m in last_result for m in markers)
