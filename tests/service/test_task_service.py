import pytest

from pytrack.models import Status
from pytrack.service import TaskService
from pytrack.repository import TaskRepository

@pytest.fixture
def service(session):
    repo = TaskRepository(session)
    return TaskService(repo)

def test_create_task(service):
    # create a task, assert id and title
    task = service.create_task(title="Test task")
    assert task.id is not None
    assert task.title == "Test task"

def test_get_all_tasks(service):
    # create two tasks, asset list length is 2
    service.create_task(title="Task 1")
    service.create_task(title="Task 2")
    all_tasks = service.get_all_tasks()
    assert len(all_tasks) == 2

def test_get_by_id(service):
    # create, then get by id, assert title matches
    task = service.create_task(title="Task to get")
    fetched_task = service.get_task_by_id(task.id)
    assert fetched_task is not None
    assert fetched_task.title == "Task to get"

def test_get_by_id_not_found(service):
    # get a non-existent id, assert raises ValueError
    with pytest.raises(ValueError):
        service.get_task_by_id(999)

def test_start_task(service):
    # create, start it, assert status is changed
    task = service.create_task(title="Task to start")
    started_task = service.start_task(task.id)
    assert started_task.status == Status.IN_PROGRESS

def test_complete_task(service):
    # create, start, complete, assert status changed
    task = service.create_task(title="Task to complete")
    service.start_task(task.id)
    completed_task = service.complete_task(task.id)
    assert completed_task.status == Status.DONE

def test_update_task(service):
    # create, update title, assert title changed
    task = service.create_task(title="Old Title")
    updated_task = service.update_task(task.id, title="New Title")
    assert updated_task.title == "New Title"

def test_delete_task(service):
    # create, delete, assert get by id raises ValueError
    task = service.create_task(title="Task to delete")
    service.delete_task(task.id)
    with pytest.raises(ValueError):
        service.get_task_by_id(task.id)