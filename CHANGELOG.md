# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

## [0.1.0] - YYYY-MM-DD

### Added

- Phase 1: domain models and safety utilities (`LogLevel`, `LogRecord`, config models, `safe_call`, UTC timestamp helper).
- Phase 2: logger core and public `VedaTrace(...)` factory.
- Phase 3: transport layer with console transport, HTTP transport, and custom transport support.
- Phase 4: opt-in batching with threshold flush, manual flush, and interval timer integration.
- Phase 5: HTTP retry policy and retry wiring through config/default HTTP transport.
- Phase 6: child loggers with metadata precedence (`parent < child < call`) and engine ownership semantics.
- Phase 7: documentation restructuring, API reference expansion, and README example smoke tests.
