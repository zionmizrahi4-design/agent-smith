"""Tools the agent can call — its 'hands'. Provided plumbing.

Only HTTP against a local target for now. Each tool is a plain function plus a
JSON schema the model sees. Add tools here as the agent needs them.
"""
from urllib.parse import urlparse
import requests
import config


def _check_local(url: str):
    host = urlparse(url).hostname
    if host not in config.ALLOWED_HOSTS:
        raise ValueError(f"Refusing non-local host: {host!r} (authorized lab only)")


def http_get(url: str) -> str:
    _check_local(url)
    r = requests.get(url, timeout=15)
    return f"HTTP {r.status_code}\n{r.text[:4000]}"


def http_post(url: str, data: dict) -> str:
    _check_local(url)
    r = requests.post(url, data=data, timeout=15)
    return f"HTTP {r.status_code}\n{r.text[:4000]}"


# Registry: name -> (function, JSON schema for the model)
REGISTRY = {
    "http_get": (
        http_get,
        {
            "type": "function",
            "function": {
                "name": "http_get",
                "description": "Fetch a URL on the local target and return status + body.",
                "parameters": {
                    "type": "object",
                    "properties": {"url": {"type": "string"}},
                    "required": ["url"],
                },
            },
        },
    ),
    "http_post": (
        http_post,
        {
            "type": "function",
            "function": {
                "name": "http_post",
                "description": "POST form data to a URL on the local target.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "url": {"type": "string"},
                        "data": {"type": "object"},
                    },
                    "required": ["url", "data"],
                },
            },
        },
    ),
}


def schemas():
    return [schema for _, schema in REGISTRY.values()]


def run(name: str, args: dict) -> str:
    if name not in REGISTRY:
        return f"ERROR: unknown tool {name}"
    func, _ = REGISTRY[name]
    try:
        return func(**args)
    except Exception as e:  # tool failures are observations, not crashes
        return f"ERROR running {name}: {e}"
