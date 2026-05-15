from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from pytrack.api.schemas import TaskIn, TaskOut, TaskUpdate
from pytrack.database.session import get_db
from pytrack.repository import TaskRepository
from pytrack.service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])


def get_repo(db: Session = Depends(get_db)) -> TaskRepository:
    return TaskRepository(db)


def get_service(repo: TaskRepository = Depends(get_repo)) -> TaskService:
    return TaskService(repo)


@router.post("", response_model=TaskOut, status_code=201)
def create_task(body: TaskIn, service: TaskService = Depends(get_service)):
    return service.create_task(title=body.title)


@router.get("", response_model=list[TaskOut])
def list_tasks(service: TaskService = Depends(get_service)):
    return service.get_all_tasks()


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int, service: TaskService = Depends(get_service)):
    try:
        return service.get_task_by_id(task_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Task not found")


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(task_id: int, body: TaskUpdate, service: TaskService = Depends(get_service)):
    try:
        service.get_task_by_id(task_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Task not found")
    return service.repo.update(task_id, title=body.title)


@router.patch("/{task_id}/start", response_model=TaskOut)
def start_task(task_id: int, service: TaskService = Depends(get_service)):
    try:
        return service.start_task(task_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.patch("/{task_id}/complete", response_model=TaskOut)
def complete_task(task_id: int, service: TaskService = Depends(get_service)):
    try:
        return service.complete_task(task_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, service: TaskService = Depends(get_service)):
    try:
        service.get_task_by_id(task_id)
    except ValueError:
        raise HTTPException(status_code=404, detail="Task not found")
    service.repo.delete(task_id)
