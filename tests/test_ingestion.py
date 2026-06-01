# PROMPT:
# Generate FastAPI ingestion tests for idempotent event ingestion.

# CHANGES MADE:
# Added duplicate-event validation.
# Added real challenge schema fields.

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


sample_event = {
    "event_id": "evt_001",
    "store_id": "ST1008",
    "camera_id": "CAM1",
    "visitor_id": "VIS001",
    "event_type": "ENTRY",
    "timestamp": "2026-04-10T12:00:00",
    "zone_id": None,
    "dwell_ms": 0,
    "is_staff": False,
    "confidence": 0.95,
    "metadata": {}
}


def test_ingest_success():

    response = client.post(
        "/events/ingest",
        json=[sample_event]
    )

    assert response.status_code == 200


def test_duplicate_event():

    client.post(
        "/events/ingest",
        json=[sample_event]
    )

    response = client.post(
        "/events/ingest",
        json=[sample_event]
    )

    data = response.json()

    assert data["duplicates"] >= 1