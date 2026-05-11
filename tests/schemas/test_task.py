import pytest
from pydantic import ValidationError

from pytrack.models.enums import Priority, Status
from pytrack.models.task import Task
from pytrack.schemas.task import TaskCreate, TaskResponse


# --- TaskCreate ---

def test_task_create_valid_minimal():
    schema = TaskCreate(title="Write tests")
    assert schema.title == "Write tests"
    assert schema.priority == Priority.MEDIUM
    assert schema.description is None


def test_task_create_with_all_fields():
    schema = TaskCreate(title="Deploy", description="To production", priority=Priority.HIGH)
    assert schema.description == "To production"
    assert schema.priority == Priority.HIGH


def test_task_create_strips_title_whitespace():
    schema = TaskCreate(title="  Write tests  ")
    assert schema.title == "Write tests"


def test_task_create_blank_title_raises():
    with pytest.raises(ValidationError, match="blank"):
        TaskCreate(title="   ")


def test_task_create_invalid_priority_raises():
    with pytest.raises(ValidationError):
        TaskCreate(title="Write tests", priority="urgent")


def test_task_create_is_immutable():
    schema = TaskCreate(title="Write tests")
    with pytest.raises(ValidationError):
        schema.title = "Changed"


# --- TaskResponse ---

def test_task_response_from_domain_object():
    task = Task(title="Write tests", priority=Priority.HIGH)
    response = TaskResponse.model_validate(task)
    assert response.title == "Write tests"
    assert response.priority == Priority.HIGH
    assert response.status == Status.TODO
    assert response.is_complete is False


def test_task_response_serializes_to_dict():
    task = Task(title="Write tests")
    response = TaskResponse.model_validate(task)
    data = response.model_dump(mode="json")  # mode="json" converts enums to their values
    assert data["title"] == "Write tests"
    assert data["status"] == "todo"
    assert data["priority"] == "medium"


def test_task_response_serializes_to_json():
    task = Task(title="Write tests")
    response = TaskResponse.model_validate(task)
    json_str = response.model_dump_json()
    assert "Write tests" in json_str
