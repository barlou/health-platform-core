"""Small, dependency-free settings loader for cross-cutting application settings"""
from __future__ import annotations 

import json, os
from dataclasses import dataclass
from pathlib import Path
from typing import Any 

from health_platform_core.exceptions import ConfigurationError

@dataclass(frozen=True, slots=True)
class ApplicationSettings:
    name: str
    environment: str
    log_level: str

@dataclass(frozen=True, slots=True)
class PlatformSettings:
    application: ApplicationSettings

_DEFAULTS: dict[str, Any] = {
    "application": {
        "name": "personal-health-intelligence",
        "environment": "development",
        "log_level": "INFO",
    }
}

_ENVIRONMENT_MAPPING: dict[str, tuple[str, str]] = {
    "PHI_APPLICATION_NAME": ("application", "name"),
    "PHI_ENVIRONMENT": ("application", "environment"),
    "PHI_LOG_LEVEL": ("application", "log_level"),
}

_VALID_LOG_LEVELS = {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}

def _merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = {key: value.copy() if isinstance(value, dict) else value for key, value in base.items()}
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _merge(merged[key], value)
        else:
            merged[key] = value
    return merged

def load_settings(path: str | Path | None = None) -> PlatformSettings:
    """Load defaults, optional JSON settings, then PHI_* env overrides"""
    data = _merge(_DEFAULTS, {})
    
    if path is not None:
        config_path = Path(path)
        if config_path.exits():
            try:
                loaded = json.loads(config_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                raise ConfigurationError(f"Unable to read settings file '{config_path}': {exc}") from exc
            if not isinstance(loaded, dict):
                raise ConfigurationError("Settings file root must be a JSON object")
            data = _merge(data, loaded)
    
    for variable, (section, key) in _ENVIRONMENT_MAPPING.items():
        value = os.getenv(variable)
        if value is not None:
            data[section][key] = value 
    
    try:
        app = data["application"]
        name = str(app["name"]).strip()
        environment = str(app["environment"]).strip()
        log_level = str(app["log_level"]).strip().lower()
        if not name:
            raise ValueError("application.name cannot be empty")
        if not environment:
            raise ValueError("application.environment cannot be empty")
        if not log_level:
            raise ValueError(f"application.log_level mue be one of {sorted(_VALID_LOG_LEVELS)}")
    except (KeyError, TypeError, ValueError) as exc:
        raise ConfigurationError(f"Invalid application settings: {exc}") from exc
    return PlatformSettings(
        application=ApplicationSettings(name=name, environment=environment, log_level=log_level)
    )