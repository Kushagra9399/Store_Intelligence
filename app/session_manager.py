# app/session_manager.py

from sqlalchemy.orm import Session

from app.models import (
    EventRecord,
    SessionRecord
)


class SessionManager:

    @staticmethod
    def process_event(
        db: Session,
        event: EventRecord
    ):

        # ====================================
        # ENTRY
        # ====================================

        if event.event_type in [
            "ENTRY",
            "REENTRY"
        ]:

            existing = (
                db.query(SessionRecord)
                .filter(
                    SessionRecord.visitor_id
                    == event.visitor_id
                )
                .first()
            )

            if not existing:

                session = SessionRecord(
                    visitor_id=event.visitor_id,
                    store_id=event.store_id,
                    session_start=event.timestamp,
                    converted=False,
                    is_staff=event.is_staff,
                    reentered=(
                        event.event_type
                        == "REENTRY"
                    )
                )

                db.add(session)

        # ====================================
        # EXIT
        # ====================================

        elif event.event_type == "EXIT":

            session = (
                db.query(SessionRecord)
                .filter(
                    SessionRecord.visitor_id
                    == event.visitor_id
                )
                .first()
            )

            if session:

                session.session_end = (
                    event.timestamp
                )

        db.commit()