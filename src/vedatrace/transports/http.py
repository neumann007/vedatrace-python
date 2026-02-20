"""HTTP transport implementation using urllib.request."""

from __future__ import annotations

import json
from typing import TYPE_CHECKING, Callable
from urllib import request as urlrequest

from vedatrace.models import LogRecord

if TYPE_CHECKING:
    from vedatrace.config import RetryConfig


class HttpTransport:
    """Transport that sends log batches to the VedaTrace ingest endpoint."""

    def __init__(
        self,
        api_key: str,
        endpoint: str = "https://ingest.vedatrace.dev/v1/logs",
        timeout_seconds: float = 5.0,
        *,
        retry: RetryConfig | None = None,
        on_error: Callable[[Exception], None] | None = None,
    ) -> None:
        self._api_key = api_key
        self._endpoint = endpoint
        self._timeout_seconds = timeout_seconds
        self._retry = retry
        self._on_error = on_error

    def emit(self, records: list[LogRecord]) -> None:
        """Send records as a JSON array using HTTP POST."""

        payload = [record.to_wire() for record in records]
        body = json.dumps(payload).encode("utf-8")

        req = urlrequest.Request(
            self._endpoint,
            data=body,
            headers={
                "Content-Type": "application/json",
                "X-API-Key": self._api_key,
            },
            method="POST",
        )

        with urlrequest.urlopen(req, timeout=self._timeout_seconds) as response:
            status = getattr(response, "status", None)
            if status is None and hasattr(response, "getcode"):
                status = response.getcode()
            if status is not None and not 200 <= int(status) < 300:
                raise RuntimeError(f"HTTP transport request failed with status {status}")

    def close(self) -> None:
        """No-op close for interface compatibility."""

        return None
