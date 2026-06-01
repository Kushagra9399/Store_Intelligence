# app/heatmap.py

from collections import defaultdict

from app.event_table import (
    EventTable
)


def heatmap(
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

    zones = defaultdict(
        lambda: {
            "visits": 0,
            "dwell": 0
        }
    )

    sessions = set()

    for e in events:

        if e.is_staff:
            continue

        sessions.add(
            e.visitor_id
        )

        if e.zone_id:

            zones[
                e.zone_id
            ]["visits"] += 1

            zones[
                e.zone_id
            ]["dwell"] += (
                e.dwell_ms
            )

    result = []

    max_visits = max(
        [v["visits"]
         for v in zones.values()],
        default=1
    )

    for zone, values in zones.items():

        score = int(
            (
                values["visits"]
                /
                max_visits
            )
            * 100
        )

        result.append(
            {
                "zone":
                    zone,

                "visit_count":
                    values["visits"],

                "avg_dwell":
                    values["dwell"],

                "score":
                    score
            }
        )

    return {

        "data_confidence":
            len(sessions) >= 20,

        "zones":
            result
    }