
from sqlalchemy.orm import Session

from backend.app.database.models import Task
from backend.app.repositories import task_repository
from backend.app.schemas.task import TaskCreate, TaskUpdate


def create_task(db: Session, task_data: TaskCreate) -> Task:
    return task_repository.create_task(db, task_data)


def get_tasks(db: Session, user_id: int = 1) -> list[Task]:
    return task_repository.get_tasks(db, user_id)


def get_task(
    db: Session,
    task_id: int,
    user_id: int = 1,
) -> Task | None:
    return task_repository.get_task(db, task_id, user_id)


def update_task(
    db: Session,
    task: Task,
    task_data: TaskUpdate,
) -> Task:
    return task_repository.update_task(db, task, task_data)


def delete_task(db: Session, task: Task) -> None:
    task_repository.delete_task(db, task)
