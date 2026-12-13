"""Exceptions for cross-cutting platform concerns"""

class HealthPlatformError(Exception):
    """Base class for errors raised by shared platform components."""

class ConfigurationError(HealthPlatformError):
    """Raised when shared application settings are missing or invalid"""