"""Unit tests for the /healthz GET and HEAD health probe endpoints."""

from fastapi.testclient import TestClient

from orchestrator.main import app


def test_healthz_get_and_head():
    client = TestClient(app)

    get_res = client.get("/healthz")
    assert get_res.status_code == 200
    body = get_res.json()
    assert body["status"] == "ok"
    assert body["service"] == "aegis-0-orchestrator"
    assert body["version"] == "2.0.0"
    assert isinstance(body["timestamp"], str) and body["timestamp"]

    head_res = client.head("/healthz")
    assert head_res.status_code == 200
    assert head_res.content == b""
