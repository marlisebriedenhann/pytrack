import pytest

from pytrack.repository.task_repository import TaskRepository


@pytest.fixture
def repo(session):
    return TaskRepository(session)

def test_task_repository_create(repo):
    task = repo.create(title="Test repository")
    assert task.id is not None
    assert task.title == "Test repository"
    assert repo.get_by_id(task.id) == task

def test_task_repository_get_all(repo):
    task1 = repo.create(title="Task 1")
    task2 = repo.create(title="Task 2")
    all_tasks = repo.get_all()
    assert len(all_tasks) == 2
    assert task1 in all_tasks
    assert task2 in all_tasks

def test_task_repository_update(repo):
    task = repo.create(title="Original Title")
    updated_task = repo.update(task.id, title="Updated Title")
    assert updated_task.title == "Updated Title"
    assert repo.get_by_id(task.id).title == "Updated Title"

def test_task_repository_delete(repo):
    task = repo.create(title="Task to delete")
    repo.delete(task.id)
    assert repo.get_by_id(task.id) is None