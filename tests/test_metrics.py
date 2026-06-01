# PROMPT:
# Generate metrics endpoint tests for visitor analytics.

# CHANGES MADE:
# Added challenge-specific visitor checks.

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_metrics_endpoint():

    response = client.get(
        "/stores/ST1008/metrics"
    )

    assert response.status_code == 200

    data = response.json()

    assert "unique_visitors" in data

    assert "conversion_rate" in data