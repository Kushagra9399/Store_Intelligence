# app/health.py

from app.event_table import (
    EventTable
)


def health(
    db
):

    latest = (
        db.query(EventTable)
        .order_by(
            EventTable.timestamp.desc()
        )
        .first()
    )

    return {

        "status":
            "healthy",

        "last_event":
            latest.timestamp
            if latest
            else None
    }