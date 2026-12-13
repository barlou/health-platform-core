import json, pytest

from health_platform_core.config import load_settings
from health_platform_core.exceptions import ConfigurationError

def test_defaults_are_loaded():
    settings = load_settings()
    assert settings.application.environment == "development"
    assert settings.application.log_level == "INFO"

def test_json_file_overrides_defaults(tmp_path):
    path = tmp_path / "settings.json"
    path.write_text(json.dumps({"application": {"name": "test-app"}}), encoding="utf-8")
    settings = load_settings(path)
    assert settings.application.name == "test-app"
    assert settings.application.environment == "development"

def test_environment_overrides_json(tmp_path, monkeypatch):
    path = tmp_path / "settings.json"
    path.write_text(json.dumps({"application" : {"environment": "test"}}), encoding="utf-8")
    monkeypatch.setenv("PHI_ENVIRONMENT", "integration")
    assert load_settings(path).application.environment == "integration"

def test_invalid_log_level_raises(monkeypatch):
    monkeypatch.setenv("PHI_LOG_LEVEL", "TRACE")
    with pytest.raises(ConfigurationError):
        load_settings()

def test_invalid_json_raises(tmp_path):
    path = tmp_path / "settings.json"
    path.write_text("{invalid", encoding="utf-8")
    with pytest.raises(ConfigurationError):
        load_settings(path)