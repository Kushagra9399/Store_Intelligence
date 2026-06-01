# app/replay.py

import json
import requests
import time


API_URL = (
    "http://localhost:8000"
)


with open(
    "events/events.jsonl"
) as f:

    batch = []

    for line in f:

        batch.append(
            json.loads(line)
        )

        if len(batch) == 100:

            requests.post(
                f"{API_URL}/events/ingest",
                json=batch
            )

            batch = []

            time.sleep(1)

    if batch:

        requests.post(
            f"{API_URL}/events/ingest",
            json=batch
        )