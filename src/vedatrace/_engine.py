"""Internal logging engine for Phase 2 logger core."""

from __future__ import annotations

from vedatrace.config import VedaTraceConfig
from vedatrace.models import LogRecord


class Engine:
    """Internal sink that accepts log records.

    Phase 2 note:
    This engine only stores records in memory for core-logger tests.
    """

    def __init__(self, config: VedaTraceConfig) -> None:
        self._config = config
        self._records: list[LogRecord] = []
        self._fail_emit = False

    def emit(self, record: LogRecord) -> None:
        """Accept a record and store it in memory."""

        if self._fail_emit:
            raise RuntimeError("engine emit failure (test)")
        self._records.append(record)

    def flush(self) -> None:
        """Flush pending records.

        Phase 2 uses in-memory storage only, so this is a no-op.
        """

        return None

    def close(self) -> None:
        """Close engine resources.

        Phase 2 uses in-memory storage only, so this is a no-op.
        """

        return None

    @property
    def _test_records(self) -> tuple[LogRecord, ...]:
        """WARNING: test-only view of in-memory records."""

        return tuple(self._records)

    def _set_fail_emit_for_tests(self, should_fail: bool) -> None:
        """WARNING: test-only helper to force emit failures."""

        self._fail_emit = should_fail
