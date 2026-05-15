from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column

from pytrack.database.base import Base
from pytrack.models.enums import Status


class TaskModel(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
    status: Mapped[Status] = mapped_column(SAEnum(Status), default=Status.TODO)
