from fastapi.testclient import TestClient

import app as nova

client = TestClient(nova.app)


def test_home_page_loads():
    r = client.get("/")
    assert r.status_code == 200
    assert "Nova" in r.text


def test_static_assets_served():
    assert client.get("/static/style.css").status_code == 200
    assert client.get("/static/script.js").status_code == 200


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_empty_message_rejected():
    r = client.post("/api/chat", json={"messages": [{"role": "user", "content": "   "}]})
    assert r.status_code == 400


def test_missing_api_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    r = client.post("/api/chat", json={"messages": [{"role": "user", "content": "Hello"}]})
    assert r.status_code == 503
    assert "GROQ_API_KEY" in r.json()["detail"]


def test_successful_reply_uses_history(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    captured = {}

    class FakeCompletions:
        def create(self, **kwargs):
            captured.update(kwargs)
            msg = type("M", (), {"content": "Hello from Nova"})
            return type("C", (), {"choices": [type("Ch", (), {"message": msg})]})

    class FakeGroq:
        def __init__(self, **_):
            self.chat = type("Chat", (), {"completions": FakeCompletions()})

    monkeypatch.setattr(nova, "Groq", FakeGroq)
    body = {"messages": [
        {"role": "user", "content": "My card is lost"},
        {"role": "assistant", "content": "I can freeze it."},
        {"role": "user", "content": "Yes please"},
    ]}
    r = client.post("/api/chat", json=body)
    assert r.status_code == 200
    assert r.json()["reply"] == "Hello from Nova"
    assert captured["messages"][0]["role"] == "system"
    assert len(captured["messages"]) == 4  # system + 3 history messages
