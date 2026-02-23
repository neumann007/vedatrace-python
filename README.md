# VedaTrace (Python SDK)

VedaTrace is a production-grade Python logging SDK that creates structured logs and delivers them through built-in transports with safety-first behavior for application code.

## Install

```bash
pip install vedatrace
```

## Quickstart

```python
from vedatrace import VedaTrace, VedaTraceConfig

config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="your-service",
    console_enabled=False,
)

logger = VedaTrace("YOUR_API_KEY", service="your-service", config=config)
logger.info("service started", {"env": "prod"})
```

## Configuration

```python
from vedatrace import BatchingConfig, RetryConfig, VedaTrace, VedaTraceConfig


def on_error(exc: Exception) -> None:
    # Handle internal SDK failures in your app telemetry.
    pass


config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="your-service",
    console_enabled=False,
    batching=BatchingConfig(enabled=True, batch_size=10, flush_interval_seconds=5.0),
    retry=RetryConfig(max_retries=3, retry_delay_seconds=1.0),
    on_error=on_error,
)

logger = VedaTrace("YOUR_API_KEY", service="your-service", config=config)
```

## Transports

Default transport behavior:
- HTTP transport is enabled by default.
- Console transport is enabled when `console_enabled=True`.

Custom transport behavior:
- Setting `config.transports` uses only your provided transports.

```python
from vedatrace import LogRecord, VedaTrace, VedaTraceConfig


class MemoryTransport:
    def __init__(self) -> None:
        self.batches: list[list[LogRecord]] = []

    def emit(self, records: list[LogRecord]) -> None:
        self.batches.append(list(records))

    def close(self) -> None:
        return None


memory = MemoryTransport()
config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="your-service",
    console_enabled=False,
    transports=[memory],
)

logger = VedaTrace("YOUR_API_KEY", service="your-service", config=config)
logger.info("stored in custom transport")
```

## Batching (opt-in)

Batching is disabled by default. Enable it with `BatchingConfig` to buffer records until threshold or timer flush.

```python
from vedatrace import BatchingConfig, VedaTrace, VedaTraceConfig

config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="your-service",
    console_enabled=False,
    batching=BatchingConfig(enabled=True, batch_size=10, flush_interval_seconds=5.0),
)

logger = VedaTrace("YOUR_API_KEY", service="your-service", config=config)
logger.info("queued log")
logger.flush()  # force-send buffered records
```

## Retry (HTTP only)

`RetryConfig` applies only to `HttpTransport`. It uses fixed-delay retries and bounded attempts.

```python
from vedatrace import RetryConfig, VedaTrace, VedaTraceConfig

config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="your-service",
    console_enabled=False,
    retry=RetryConfig(max_retries=3, retry_delay_seconds=1.0),
)

logger = VedaTrace("YOUR_API_KEY", service="your-service", config=config)
logger.info("event")
```

## Child loggers (contextual logging)

```python
from vedatrace import VedaTrace

parent = VedaTrace("YOUR_API_KEY", service="your-service")
api_logger = parent.child({"module": "api"})
api_logger.info("request handled", {"request_id": "123"})
```

Metadata precedence is: `parent defaults < child defaults < per-call metadata`.
Child loggers share the same engine; calling `child.close()` does not tear down parent-owned resources.

## Safety guarantees

- Public logging methods never raise (`debug`, `info`, `warning`, `error`, `fatal`, `flush`, `close`).
- Internal failures are routed to `on_error(Exception)` when configured.

## License

MIT
