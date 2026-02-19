"""Transport interfaces for VedaTrace."""

from vedatrace.transports.base import Transport
from vedatrace.transports.console import ConsoleTransport

__all__ = ["Transport", "ConsoleTransport"]
