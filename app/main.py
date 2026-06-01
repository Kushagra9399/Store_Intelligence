from fastapi import FastAPI
from sqlalchemy.orm import Session

from app.models import Event

from app.database import (
    Base,
    engine,
    SessionLocal
)

from app.ingestion import (
    ingest_events
)

from app.metrics import (
    store_metrics
)

from app.funnel import (
    funnel
)

from app.anomalies import (
    get_anomalies
)

from app.health import (
    health
)

from app.transaction_table import TransactionTable

Base.metadata.create_all(
    bind=engine
)

app = FastAPI()

from app.middleware import (
    LoggingMiddleware
)

app.add_middleware(
    LoggingMiddleware
)

@app.post(
    "/events/ingest"
)
def ingest(
    events: list[Event]
):

    db = SessionLocal()

    result = ingest_events(
        db,
        events
    )

    db.close()

    return result


@app.get(
    "/stores/{store_id}/metrics"
)
def metrics(
    store_id: str
):

    db = SessionLocal()

    result = store_metrics(
        db,
        store_id
    )

    db.close()

    return result


@app.get(
    "/stores/{store_id}/funnel"
)
def get_funnel(
    store_id: str
):

    db = SessionLocal()

    result = funnel(
        db,
        store_id
    )

    db.close()

    return result


@app.get(
    "/stores/{store_id}/anomalies"
)
def anomalies(
    store_id: str
):

    return get_anomalies()


@app.get("/health")
def get_health():

    db = SessionLocal()

    result = health(
        db
    )

    db.close()

    return result


from app.heatmap import (
    heatmap
)

@app.get(
    "/stores/{store_id}/heatmap"
)
def get_heatmap(
    store_id: str
):

    db = SessionLocal()

    result = heatmap(
        db,
        store_id
    )

    db.close()

    return result

@app.get("/metrics")
def metrics_default():

    db = SessionLocal()

    result = store_metrics(
        db,
        "ST1008"
    )

    db.close()

    return result


@app.get("/funnel")
def funnel_default():

    db = SessionLocal()

    result = funnel(
        db,
        "ST1008"
    )

    db.close()

    return result


@app.get("/anomalies")
def anomalies_default():

    return get_anomalies()


@app.get("/heatmap")
def heatmap_default():

    db = SessionLocal()

    result = heatmap(
        db,
        "ST1008"
    )

    db.close()

    return result