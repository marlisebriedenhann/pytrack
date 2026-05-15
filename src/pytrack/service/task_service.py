from pytrack.database.models import TaskModel
from pytrack.models.enums import Status
from pytrack.repository import TaskRepository


class TaskService:
    def __init__(self, repo: TaskRepository):
        self.repo = repo

    def create_task(self, title: str) -> TaskModel:
        return self.repo.create(title=title)

    def get_all_tasks(self) -> list[TaskModel]:
        return self.repo.get_all()

    def get_task_by_id(self, task_id: int) -> TaskModel:
        task = self.repo.get_by_id(task_id)
        if task is None:
            raise ValueError(f"Task {task_id} not found")
        return task

    def start_task(self, task_id: int) -> TaskModel:
        task = self.get_task_by_id(task_id)
        if task.status != Status.TODO:
            raise ValueError(f"Cannot start a task with status '{task.status.value}'")
        return self.repo.update(task_id, status=Status.IN_PROGRESS)

    def complete_task(self, task_id: int) -> TaskModel:
        task = self.get_task_by_id(task_id)
        if task.status != Status.IN_PROGRESS:
            raise ValueError(f"Cannot complete a task with status '{task.status.value}'")
        return self.repo.update(task_id, status=Status.DONE)
    
    def update_task(self, task_id: int, title: str) -> TaskModel:
        return self.repo.update(task_id, title=title)
    
    def delete_task(self, task_id: int) -> None:
        self.get_task_by_id(task_id)  # will raise ValueError if not found
        self.repo.delete(task_id)
