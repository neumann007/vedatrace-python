"""Tests for Phase 2 logger core (no transports)."""

from __future__ import annotations

import pathlib
import sys
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from vedatrace._engine import Engine
from vedatrace.config import VedaTraceConfig
from vedatrace.logger import Logger
from vedatrace.models import LogLevel


class TestLoggerCore(unittest.TestCase):
    def setUp(self) -> None:
        self.config = VedaTraceConfig(api_key="test-key", service="orders")
        self.engine = Engine(self.config)
        self.logger = Logger(self.config, self.engine)

    def test_public_methods_can_be_called_without_raising(self) -> None:
        self.logger.debug("d")
        self.logger.info("i")
        self.logger.warning("w")
        self.logger.error("e")
        self.logger.fatal("f")
        self.logger.flush()
        self.logger.close()

    def test_log_call_creates_record_and_engine_stores_it(self) -> None:
        self.logger.info("hello world", metadata={"request_id": "abc-123"})
        records = self.engine._test_records
        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record.level, LogLevel.INFO)
        self.assertEqual(record.message, "hello world")
        self.assertEqual(record.service, "orders")
        self.assertEqual(record.metadata, {"request_id": "abc-123"})
