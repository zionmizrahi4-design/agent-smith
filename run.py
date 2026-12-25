"""Entry point. Provided plumbing.

Usage:
    python run.py
"""
import config
from agent import loop


def main():
    if not config.OPENAI_API_KEY:
        raise SystemExit("No OPENAI_API_KEY set. Copy .env.example to .env and add a key.")
    print(f"Target: {config.TARGET_URL}  |  Model: {config.MODEL}  |  Max steps: {config.MAX_STEPS}")
    loop.run()


if __name__ == "__main__":
    main()
