# PROMPT:
# Generate funnel analytics tests.

# CHANGES MADE:
# Added challenge stages validation.

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_funnel_endpoint():

    response = client.get(
        "/stores/ST1008/funnel"
    )

    assert response.status_code == 200

    data = response.json()

    assert "entry" in data

    assert "zone_visit" in data

    assert "billing" in data

    assert "purchase" in data