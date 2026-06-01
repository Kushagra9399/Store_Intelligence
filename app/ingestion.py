from sqlalchemy.orm import Session

from app.event_table import EventTable


def ingest_events(
    db: Session,
    events
):

    inserted = 0

    duplicates = 0

    for event in events:

        existing = db.get(
            EventTable,
            event.event_id
        )

        if existing:

            duplicates += 1

            continue

        row = EventTable(
            event_id=event.event_id,
            store_id=event.store_id,
            camera_id=event.camera_id,
            visitor_id=event.visitor_id,
            event_type=event.event_type,
            timestamp=str(event.timestamp),
            zone_id=event.zone_id,
            dwell_ms=event.dwell_ms,
            is_staff=event.is_staff,
            confidence=event.confidence,
            metadata_json=event.metadata
        )

        db.add(row)

        inserted += 1

    db.commit()

    return {
        "inserted": inserted,
        "duplicates": duplicates
    }