from pytrack.database.models import TaskModel
from pytrack.models.enums import Status


class TaskRepository:
    def __init__(self, db):
        self.db = db

    def create(self, title: str) -> TaskModel:
        task = TaskModel(title=title)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get_by_id(self, task_id: int) -> TaskModel | None:
        return self.db.get(TaskModel, task_id)

    def get_all(self) -> list[TaskModel]:
        return self.db.query(TaskModel).all()

    def update(self, task_id: int, title: str | None = None, status: Status | None = None) -> TaskModel | None:
        task = self.get_by_id(task_id)
        if not task:
            return None
        if title is not None:
            task.title = title
        if status is not None:
            task.status = status
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete(self, task_id: int) -> None:
        task = self.get_by_id(task_id)
        if task:
            self.db.delete(task)
            self.db.commit()
