from __future__ import annotations
from typing import Any
from log_framework import DataLogger, FlushStrategy, LogLevel

class PlatformLogger:
    
    def __init__(self, backend: DataLogger) -> None:
        self._backend = backend
    
    def debug(self, message: str, *, operation: str = "application", extra: dict[str, Any] | None = None) -> None:
        self._backend.debug(operation, message, extra=extra or {})
    
    def info(self, message: str, *, operation: str = "application", extra: dict[str, Any] | None = None) -> None:
        self._backend.info(operation, message, extra=extra or {})

    def warning(self, message: str, *, operation: str = "application", extra: dict[str, Any] | None = None) -> None:
        self._backend.warning(operation, message, extra=extra or {})
    
    def error(self, message: str, *, operation: str = "application", exc: BaseException | None = None, extra: dict[str, Any] | None = None) -> None:
        self._backend.error(operation, message, exc=exc, extra=extra or {})
    
    def critical(self, message: str, *, operation: str = "application", extra: dict[str, Any] | None = None) -> None:
        self._backend.critical(operation, message, extra=extra or {})
    
    def flush(self) -> bool:
        return self._backend.flush()

def get_logger(component: str, *, flush_strategy: FlushStrategy | None = None, log_dir: str = "/tmp/data_logs", min_level: LogLevel = LogLevel.DEBUG, echo_to_console: bool = True) -> PlatformLogger:
    backend = DataLogger(
        job_part=component, 
        flush_strategy=flush_strategy,
        log_dir=log_dir,
        min_level=min_level,
        echo_to_console=echo_to_console,
    )
    return PlatformLogger(backend)