"""Public logger core for Phase 2 (no transports)."""

from __future__ import annotations

from vedatrace._engine import Engine
from vedatrace.config import VedaTraceConfig
from vedatrace.models import LogLevel, Metadata, LogRecord
from vedatrace.safe import safe_call


class Logger:
    """Logger facade with non-throwing public methods."""

    def __init__(self, config: VedaTraceConfig, engine: Engine) -> None:
        self._config = config
        self._engine = engine

    def debug(self, message: str, metadata: Metadata | None = None) -> None:
        self._safe_log(LogLevel.DEBUG, message, metadata)

    def info(self, message: str, metadata: Metadata | None = None) -> None:
        self._safe_log(LogLevel.INFO, message, metadata)

    def warning(self, message: str, metadata: Metadata | None = None) -> None:
        self._safe_log(LogLevel.WARNING, message, metadata)

    def error(self, message: str, metadata: Metadata | None = None) -> None:
        self._safe_log(LogLevel.ERROR, message, metadata)

    def fatal(self, message: str, metadata: Metadata | None = None) -> None:
        self._safe_log(LogLevel.FATAL, message, metadata)

    def flush(self) -> None:
        safe_call(
            self._engine.flush,
            on_error=self._config.on_error,
            default=None,
        )

    def close(self) -> None:
        safe_call(
            self._engine.close,
            on_error=self._config.on_error,
            default=None,
        )

    def _safe_log(
        self,
        level: LogLevel,
        message: str,
        metadata: Metadata | None,
    ) -> None:
        safe_call(
            lambda: self._emit_record(level, message, metadata),
            on_error=self._config.on_error,
            default=None,
        )

    def _emit_record(
        self,
        level: LogLevel,
        message: str,
        metadata: Metadata | None,
    ) -> None:
        record = LogRecord.create(
            level=level,
            message=message,
            service=self._config.service,
            metadata={} if metadata is None else metadata,
        )
        self._engine.emit(record)
