from pytrack.database.models import TaskModel

class TaskRepository:
    def __init__(self, db):
        self.db = db

    def create(self, title):
        task = TaskModel(title=title)
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task

    def get_by_id(self, task_id):
        return self.db.query(TaskModel).filter(TaskModel.id == task_id).first()
    
    def get_all(self):
        return self.db.query(TaskModel).all()

    def update(self, task_id: int, title: str) -> TaskModel | None:
        task = self.get_by_id(task_id)
        if not task:
            return None
        task.title = title
        self.db.commit()
        self.db.refresh(task)
        return task

    def delete(self, task_id: int) -> None:
        task = self.get_by_id(task_id)
        if task:
            self.db.delete(task)
            self.db.commit()