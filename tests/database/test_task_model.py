from pytrack.database.models import TaskModel


def test_task_model_can_be_created(session):
    task = TaskModel(title="Write tests")
    session.add(task)
    session.commit()
    assert task.id is not None

def test_task_model_can_be_retrieved(session):
    task = TaskModel(title="Write tests")
    session.add(task)
    session.commit()

    retrieved = session.get(TaskModel, task.id)
    assert retrieved.title == "Write tests"

def test_task_model_can_be_updated(session):
    # create, commit, mutate, commit again, retrieve an assert new value
    task = TaskModel(title="Write tests")
    session.add(task)
    session.commit()

    task.title = "Update tests"
    session.commit()

    retrieved = session.get(TaskModel, task.id)
    assert retrieved.title == "Update tests"

def test_task_model_can_be_deleted(session):
    # create, commit, delete, commit, assert session.get returns None
    task = TaskModel(title="Write tests")
    session.add(task)
    session.commit()

    task_id = task.id
    session.delete(task)
    session.commit()

    assert session.get(TaskModel, task_id) is None