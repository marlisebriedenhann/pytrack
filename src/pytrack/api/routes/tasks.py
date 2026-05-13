from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from pytrack.api.schemas import TaskIn, TaskOut, TaskUpdate
from pytrack.database.session import get_db
from pytrack.repository import TaskRepository

router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_repo(db: Session = Depends(get_db)) -> TaskRepository:
    return TaskRepository(db)


@router.post("", response_model=TaskOut, status_code=201)
def create_task(body: TaskIn, repo: TaskRepository = Depends(get_repo)):
    return repo.create(title=body.title)


@router.get("", response_model=list[TaskOut])
def list_tasks(repo: TaskRepository = Depends(get_repo)):
    return repo.get_all()


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int, repo: TaskRepository = Depends(get_repo)):
    task = repo.get_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(task_id: int, body: TaskUpdate, repo: TaskRepository = Depends(get_repo)):
    task = repo.update(task_id, title=body.title)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, repo: TaskRepository = Depends(get_repo)):
    task = repo.get_by_id(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    repo.delete(task_id)
