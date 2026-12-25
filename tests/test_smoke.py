"""Smoke tests — prove the pieces import and wire up. Grow your real tests here."""
from agent import tools
from agent.state import State


def test_tool_schemas_present():
    schemas = tools.schemas()
    names = {s["function"]["name"] for s in schemas}
    assert {"http_get", "http_post"} <= names


def test_non_local_host_refused():
    out = tools.run("http_get", {"url": "http://example.com"})
    assert "Refusing non-local host" in out


def test_state_records_and_summarizes():
    s = State(target_url="http://127.0.0.1:8080")
    assert "No actions" in s.summary()
    s.record("http_get(...)", "HTTP 200\nhello")
    assert "hello" in s.summary()
