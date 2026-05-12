from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

engine = create_engine("sqlite:///pytrack.db")


def get_db() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
