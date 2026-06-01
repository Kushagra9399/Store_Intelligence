# app/middleware.py

import uuid
import time

from starlette.middleware.base import (
    BaseHTTPMiddleware
)

from app.logging_config import (
    log_request
)


class LoggingMiddleware(
    BaseHTTPMiddleware
):

    async def dispatch(
        self,
        request,
        call_next
    ):

        trace_id = str(
            uuid.uuid4()
        )

        start = time.time()

        response = await call_next(
            request
        )

        latency = (
            time.time()
            - start
        ) * 1000

        log_request(
            trace_id=trace_id,
            endpoint=request.url.path,
            latency_ms=round(
                latency,
                2
            ),
            status_code=response.status_code
        )

        response.headers[
            "X-Trace-ID"
        ] = trace_id

        return response