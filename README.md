# VedaTrace Python SDK

VedaTrace is a production-grade logging SDK for Python applications.

## Installation

Installation instructions will be provided in a future release.

## Quickstart

Quickstart examples will be added in a future release.

## Quickstart (Phase 2)

```python
from vedatrace import VedaTrace

logger = VedaTrace(api_key="YOUR_API_KEY", service="my-service")
logger.info("hello from vedatrace")
```

## Transports (Phase 3)

Default behavior:
- Console transport is enabled when `config.console_enabled` is `True`.
- HTTP transport is included by default.

Disable console output:

```python
from vedatrace import VedaTrace, VedaTraceConfig

config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="my-service",
    console_enabled=False,
)
logger = VedaTrace(api_key="YOUR_API_KEY", service="my-service", config=config)
logger.info("sent to http transport only")
```

Custom transport skeleton (overrides defaults when supplied via `config.transports`):

```python
from vedatrace import VedaTrace, VedaTraceConfig, Transport


class MyTransport:
    def emit(self, records):
        pass

    def close(self):
        pass


config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="my-service",
    transports=[MyTransport()],
)
logger = VedaTrace(api_key="YOUR_API_KEY", service="my-service", config=config)
```

## Batching (Opt-in)

Batching is disabled by default and must be enabled in `BatchingConfig`:

```python
from vedatrace import BatchingConfig, VedaTrace, VedaTraceConfig

config = VedaTraceConfig(
    api_key="YOUR_API_KEY",
    service="my-service",
    batching=BatchingConfig(
        enabled=True,
        batch_size=10,
        flush_interval_seconds=5.0,
    ),
)

logger = VedaTrace(api_key="YOUR_API_KEY", service="my-service", config=config)
logger.info("batched log")
logger.flush()
```

## Features

- Structured logging API (planned)
- Context propagation and metadata enrichment (planned)
- Transport/export integrations (planned)
- Stable, minimal public SDK surface (planned)

## Versioning & Stability

This SDK is currently in bootstrap status at `0.0.0`.
Public API stability is not yet guaranteed until a stable release policy is published.

## Core Types (Phase 1)

- `LogLevel`: enum for wire log levels (`debug`, `info`, `warning`, `error`, `fatal`).
- `LogRecord`: immutable log schema model with `to_wire()` serialization.
- `VedaTraceConfig`: root SDK configuration object.
- `BatchingConfig`: batching settings (opt-in by default).
- `RetryConfig`: retry policy settings.
- `now_utc_iso8601`: UTC timestamp utility returning RFC3339-like strings.
- `safe_call`: non-throwing execution wrapper for public SDK boundaries.

## Developer Commands

Use these stdlib-only checks during development:

```bash
python -m compileall src
python -m unittest -v
python -c "import vedatrace; print(vedatrace.__version__)"
```

TODO: Add `src/vedatrace/py.typed` once the package has a committed typed API surface and packaging configuration for typed distribution.

## Release Checklist (Draft)

- Run tests
- Bump version
- Build sdist/wheel (placeholder)
- Twine check (placeholder)
- Publish dry-run (placeholder)
