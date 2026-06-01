# Store Intelligence

## Setup

```bash
git clone <repo>
cd store-intelligence

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

## Aritecture

Video Feed
    │
    ▼
YOLO Detection
    │
    ▼
ByteTrack Tracking
    │
    ▼
Event Generation
    │
    ▼
SQLite Storage
    │
    ▼
FastAPI Analytics Layer
    │
 ┌──┼──┬──┐
 ▼  ▼  ▼  ▼
Metrics Funnel  Heatmap Anomalies