from app.event_table import EventTable
from app.transaction_table import TransactionTable


def store_metrics(
    db,
    store_id
):

    events = (
        db.query(EventTable)
        .filter(
            EventTable.store_id == store_id
        )
        .all()
    )

    txns = (
        db.query(TransactionTable)
        .filter(
            TransactionTable.store_id == store_id
        )
        .all()
    )

    visitors = {
        e.visitor_id
        for e in events
        if not e.is_staff
    }

    revenue = sum(
        t.nmv
        for t in txns
    )

    purchases = len(
        set(
            t.invoice_number
            for t in txns
        )
    )

    conversion = 0

    if visitors:

        conversion = (
            purchases
            /
            len(visitors)
        )

    dwells = [
        e.dwell_ms
        for e in events
        if e.dwell_ms > 0
    ]

    avg_dwell = 0

    if dwells:

        avg_dwell = (
            sum(dwells)
            /
            len(dwells)
        )

    return {

        "store_id": store_id,

        "unique_visitors":
            len(visitors),

        "transactions":
            purchases,

        "revenue":
            round(revenue, 2),

        "conversion_rate":
            round(conversion, 2),

        "avg_dwell_ms":
            avg_dwell
    }