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
