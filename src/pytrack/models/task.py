from __future__ import annotations

from datetime import datetime, timezone
from uuid import UUID, uuid4

from .enums import Priority, Status


class Task:
    def __init__(
        self,
        title: str,
        priority: Priority = Priority.MEDIUM,
        description: str | None = None,
    ) -> None:
        if not title.strip():
            raise ValueError("Title cannot be blank")
        self._id: UUID = uuid4()
        self._title: str = title
        self._description: str | None = description
        self._priority: Priority = priority
        self._status: Status = Status.TODO
        self._created_at: datetime = datetime.now(timezone.utc)
        self._updated_at: datetime = self._created_at

    # --- identity (read-only) ---

    @property
    def id(self) -> UUID:
        return self._id

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def updated_at(self) -> datetime:
        return self._updated_at

    # --- mutable fields (like attr_accessor in Ruby) ---

    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Title cannot be blank")
        self._title = value
        self._touch()

    @property
    def description(self) -> str | None:
        return self._description

    @description.setter
    def description(self, value: str | None) -> None:
        self._description = value
        self._touch()

    @property
    def priority(self) -> Priority:
        return self._priority

    @priority.setter
    def priority(self, value: Priority) -> None:
        self._priority = value
        self._touch()

    # --- status (controlled via methods, not direct assignment) ---

    @property
    def status(self) -> Status:
        return self._status

    @property
    def is_complete(self) -> bool:
        return self._status == Status.DONE

    def start(self) -> None:
        if self._status != Status.TODO:
            raise ValueError(f"Cannot start a task with status '{self._status.value}'")
        self._status = Status.IN_PROGRESS
        self._touch()

    def complete(self) -> None:
        if self._status == Status.DONE:
            return
        self._status = Status.DONE
        self._touch()

    # --- internal ---

    def _touch(self) -> None:
        self._updated_at = datetime.now(timezone.utc)

    def __repr__(self) -> str:
        return f"Task(id={self._id!r}, title={self._title!r}, status={self._status.value!r})"
