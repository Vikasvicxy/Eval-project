"""
Unit tests for the Requirement 2 starter app.

Your Dockerfile's `test` stage must run these, and a red test must fail the
image build. Verify that by breaking one on purpose.
"""
from app import app


def test_healthz_returns_200():
    with app.test_client() as client:
        response = client.get("/healthz")
        assert response.status_code == 200
        assert response.get_json()["status"] == "ok"


def test_index_reports_injected_config(monkeypatch):
    monkeypatch.setenv("APP_NAME", "req2-api")
    monkeypatch.setenv("APP_TIER", "test")
    monkeypatch.setenv("DB_PASSWORD", "unit-test-secret")

    with app.test_client() as client:
        response = client.get("/")
        assert response.status_code == 200

        body = response.get_json()
        assert body["service"] == "req2-api"
        assert body["tier"] == "test"
        # The secret must be reported as present, never echoed back.
        assert body["secret_loaded"] is True
        assert "unit-test-secret" not in response.get_data(as_text=True)
