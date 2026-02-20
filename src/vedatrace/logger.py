"""Public logger core for Phase 2 (no transports)."""

from __future__ import annotations

from vedatrace._engine import Engine
from vedatrace.config import VedaTraceConfig
from vedatrace.models import LogLevel, Metadata, LogRecord
from vedatrace.safe import safe_call


def merge_metadata(parent: Metadata, child: Metadata, call: Metadata) -> Metadata:
    """Merge metadata with precedence parent < child < call."""

    merged: Metadata = dict(parent)
    merged.update(dict(child))
    merged.update(dict(call))
    return merged


class Logger:
    """Logger facade with non-throwing public methods."""

    def __init__(self, config: VedaTraceConfig, engine: Engine) -> None:
        self._config = config
        self._engine = engine

    def debug(self, message: str, metadata: Metadata | None = None) -> None:
        safe_call(
            lambda: self._emit_record(LogLevel.DEBUG, message, metadata),
            on_error=self._config.on_error,
            default=None,
        )

    def info(self, message: str, metadata: Metadata | None = None) -> None:
        safe_call(
            lambda: self._emit_record(LogLevel.INFO, message, metadata),
            on_error=self._config.on_error,
            default=None,
        )

    def warning(self, message: str, metadata: Metadata | None = None) -> None:
        safe_call(
            lambda: self._emit_record(LogLevel.WARNING, message, metadata),
            on_error=self._config.on_error,
            default=None,
        )

    def error(self, message: str, metadata: Metadata | None = None) -> None:
        safe_call(
            lambda: self._emit_record(LogLevel.ERROR, message, metadata),
            on_error=self._config.on_error,
            default=None,
        )

    def fatal(self, message: str, metadata: Metadata | None = None) -> None:
        safe_call(
            lambda: self._emit_record(LogLevel.FATAL, message, metadata),
            on_error=self._config.on_error,
            default=None,
        )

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

    def _emit_record(
        self,
        level: LogLevel,
        message: str,
        metadata: Metadata | None,
    ) -> None:
        resolved_metadata: Metadata = {} if metadata is None else dict(metadata)
        record = LogRecord.create(
            level=level,
            message=message,
            service=self._config.service,
            metadata=resolved_metadata,
        )
        self._engine.emit(record)
