# app/logging_config.py

import logging
import json

logger = logging.getLogger(
    "store_intelligence"
)

logger.setLevel(
    logging.INFO
)

handler = logging.StreamHandler()

formatter = logging.Formatter(
    "%(message)s"
)

handler.setFormatter(
    formatter
)

logger.addHandler(
    handler
)


def log_request(
    trace_id,
    endpoint,
    latency_ms,
    status_code,
    store_id=None,
    event_count=None
):

    logger.info(
        json.dumps(
            {
                "trace_id": trace_id,
                "endpoint": endpoint,
                "store_id": store_id,
                "latency_ms": latency_ms,
                "event_count": event_count,
                "status_code": status_code
            }
        )
    )