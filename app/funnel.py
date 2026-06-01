from app.event_table import EventTable
from app.transaction_table import TransactionTable


def funnel(
    db,
    store_id
):

    entries = (
        db.query(EventTable)
        .filter(
            EventTable.store_id == store_id
        )
        .all()
    )

    visitors = {
        e.visitor_id
        for e in entries
    }

    zone_visitors = {
        e.visitor_id
        for e in entries
        if e.zone_id
    }

    purchases = (
        db.query(TransactionTable)
        .filter(
            TransactionTable.store_id == store_id
        )
        .count()
    )

    return {

        "entry":
            len(visitors),

        "zone_visit":
            len(zone_visitors),

        "billing":
            purchases,

        "purchase":
            purchases
    }