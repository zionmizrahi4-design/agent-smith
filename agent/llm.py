"""LLM client. Provided plumbing.

OpenRouter is OpenAI-compatible, so the official `openai` SDK works by just
pointing base_url at it. Swapping models = changing MODEL in .env, nothing here.
"""
from openai import OpenAI
import config

_client = OpenAI(base_url=config.OPENAI_BASE_URL, api_key=config.OPENAI_API_KEY)


def chat(messages, tools=None):
    """Send messages (and optional tool schemas) to the model.

    Returns the raw message object. A refusal comes back as normal content with
    no tool_calls — the caller decides what to do with that (see brain.py).
    """
    resp = _client.chat.completions.create(
        model=config.MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto" if tools else None,
    )
    return resp.choices[0].message
