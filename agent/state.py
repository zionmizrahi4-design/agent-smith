"""What the agent knows so far. Provided starting point — grow it.

The richer and cleaner this state is, the better your brain can reason. How you
represent state is itself a design decision worth defending in an interview.
"""
from dataclasses import dataclass, field


@dataclass
class State:
    target_url: str
    history: list = field(default_factory=list)  # list of {action, result}
    owned: bool = False

    def record(self, action: str, result: str):
        self.history.append({"action": action, "result": result})

    def summary(self) -> str:
        """A compact text view of progress for the model. Keep it tight —
        this is what grows your token cost each step, so trim aggressively."""
        if not self.history:
            return "No actions taken yet."
        lines = []
        for i, h in enumerate(self.history, 1):
            lines.append(f"[{i}] action: {h['action']}\n    result: {h['result'][:500]}")
        return "\n".join(lines)
