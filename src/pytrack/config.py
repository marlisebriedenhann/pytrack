from pydantic_settings import BaseSettings
from functools import lru_cache

class PyTrackConfig(BaseSettings):
    database_url: str = "sqlite:///pytrack.db"


@lru_cache
def get_settings() -> PyTrackConfig:
    return PyTrackConfig()