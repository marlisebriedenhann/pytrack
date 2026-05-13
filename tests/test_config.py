import pytest
from pytrack.config import PyTrackConfig, get_settings

def test_default_database_url():
    config = PyTrackConfig()
    assert config.database_url == "sqlite:///pytrack.db"

def test_database_url_can_be_overridden_by_env_var(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite:///test.db")
    config = PyTrackConfig()
    assert config.database_url == "sqlite:///test.db"

def test_settings_is_a_singleton():
    assert get_settings() is get_settings()