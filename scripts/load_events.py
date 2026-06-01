import json
import requests

events = []

with open("events/events.jsonl") as f:
    for line in f:
        events.append(json.loads(line))

r = requests.post(
    "http://127.0.0.1:8000/events/ingest",
    json=events
)

print(r.json())