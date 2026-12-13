from unittest.mock import Mock
from health_platform_core.logging.adapter import PlatformLogger

def test_info_delegates_to_data_logger_api():
    backend = Mock()
    logger = PlatformLogger(backend)
    logger.info("Started", operation="collect", extra={"run_id": "abc"})
    backend.info.assert_called_once_with("collect", "Started", extra={"run_id": "abc"})

def test_error_forwards_exception():
    backend = Mock()
    logger = PlatformLogger(backend)
    error = RuntimeError("failure")
    logger.error("Failed", operation="load", exc=error)
    backend.error.assert_called_once_with("load", "Failed", exc=error, extra={})

def test_flush_returns_backend_result():
    backend = Mock()
    backend.flush.return_value = True
    assert PlatformLogger(backend).flush() is True