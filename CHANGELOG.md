# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

- (Nothing yet)

## 0.1.2 - 2026-02-25

### Changed

- Update project URLs metadata for PyPI

## [0.1.0] - 2026-02-20

### Added

- Structured logging domain models with typed metadata, UTC ISO-8601 timestamps, and wire-ready records.
- Safe execution utilities and non-throwing public logger methods.
- Public logger API with `VedaTrace(...)` factory, level methods, `flush()`, `close()`, and child logger support.
- Configuration models for console toggling, batching, retry, custom transports, and `on_error` callbacks.
- Transport abstraction with built-in `ConsoleTransport` and `HttpTransport`, plus support for custom transports.
- Opt-in batching with threshold-based flush, manual flush, and periodic timer-based flush.
- HTTP retry policy with fixed delay and bounded attempts.
- Child logger metadata precedence (`parent < child < per-call`) and shared-engine ownership semantics.
- User documentation, examples, and test coverage for public behavior.
