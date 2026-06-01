# app/conversion_engine.py

from datetime import timedelta

from sqlalchemy.orm import Session

from app.models import (
    SessionRecord,
    EventRecord,
    TransactionRecord
)


class ConversionEngine:

    @staticmethod
    def correlate(
        db: Session
    ):

        transactions = (
            db.query(
                TransactionRecord
            ).all()
        )

        updated = 0

        for txn in transactions:

            window_start = (
                txn.timestamp
                - timedelta(minutes=5)
            )

            billing_events = (
                db.query(EventRecord)
                .filter(
                    EventRecord.store_id
                    == txn.store_id,

                    EventRecord.event_type.in_([
                        "BILLING_QUEUE_JOIN",
                        "ZONE_ENTER"
                    ]),

                    EventRecord.timestamp
                    >= window_start,

                    EventRecord.timestamp
                    <= txn.timestamp
                )
                .all()
            )

            for event in billing_events:

                session = (
                    db.query(SessionRecord)
                    .filter(
                        SessionRecord.visitor_id
                        == event.visitor_id
                    )
                    .first()
                )

                if (
                    session
                    and not session.converted
                ):

                    session.converted = True

                    updated += 1

        db.commit()

        return updated