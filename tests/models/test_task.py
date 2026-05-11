import pytest

from pytrack.models import Priority, Status, Task


def test_task_created_with_defaults():
    task = Task(title="Write tests")
    assert task.title == "Write tests"
    assert task.priority == Priority.MEDIUM
    assert task.status == Status.TODO
    assert not task.is_complete


def test_task_created_with_custom_priority():
    task = Task(title="Deploy hotfix", priority=Priority.HIGH)
    assert task.priority == Priority.HIGH


def test_task_has_id_and_timestamps():
    task = Task(title="Write tests")
    assert task.id is not None
    assert task.created_at is not None
    assert task.updated_at == task.created_at


def test_task_start():
    task = Task(title="Write tests")
    task.start()
    assert task.status == Status.IN_PROGRESS


def test_task_complete():
    task = Task(title="Write tests")
    task.start()
    task.complete()
    assert task.status == Status.DONE
    assert task.is_complete


def test_task_complete_is_idempotent():
    task = Task(title="Write tests")
    task.start()
    task.complete()
    task.complete()  # should not raise
    assert task.is_complete


def test_task_cannot_start_if_already_in_progress():
    task = Task(title="Write tests")
    task.start()
    with pytest.raises(ValueError, match="Cannot start"):
        task.start()


def test_blank_title_raises_on_create():
    with pytest.raises(ValueError, match="blank"):
        Task(title="   ")


def test_blank_title_raises_on_update():
    task = Task(title="Write tests")
    with pytest.raises(ValueError, match="blank"):
        task.title = ""


def test_updated_at_changes_on_title_mutation():
    task = Task(title="Write tests")
    before = task.updated_at
    task.title = "Updated title"
    assert task.updated_at >= before


def test_task_repr():
    task = Task(title="Write tests")
    assert "Write tests" in repr(task)
    assert "todo" in repr(task)

def test_description_can_be_set():
    task = Task(title="Write tests")
    task.description = "This is a test task."
    assert task.description == "This is a test task."

def test_task_description_can_be_none():
    task = Task(title="Write tests")
    task.description = None
    assert task.description is None
