from sqlalchemy.orm import Session
from fastapi import HTTPException

from app import schemas
from app.repositories import task_repository


VALID_SORT_FIELDS = [
    "created_at",
    "due_date",
    "title",
    "priority",
    "category"
]


# Create Task
def create_task(
    db: Session,
    task: schemas.TaskCreate,
    user_id: int
):
    task_data = {
        "title": task.title,
        "description": task.description,
        "due_date": task.due_date,
        "status": task.status,
        "priority": task.priority,
        "category": task.category,
        "owner_id": user_id
    }

    return task_repository.create_task(
        db=db,
        task_data=task_data
    )


# List/Search/Filter/Sort Tasks
def list_tasks(
    db: Session,
    user_id: int,
    search=None,
    status=None,
    due_date=None,
    skip=0,
    limit=10,
    sort_by="created_at",
    order="asc"
):
    if sort_by not in VALID_SORT_FIELDS:
        raise HTTPException(
            status_code=400,
            detail="Invalid sort field"
        )

    return task_repository.get_tasks(
        db=db,
        user_id=user_id,
        search=search,
        status=status,
        due_date=due_date,
        skip=skip,
        limit=limit,
        sort_by=sort_by,
        order=order
    )


# Get Single Task
def get_task(
    db: Session,
    task_id: int,
    user_id: int
):
    task = task_repository.get_task_by_id(
        db=db,
        task_id=task_id,
        user_id=user_id
    )

    if not task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# Update Task
def update_task(
    db: Session,
    task_id: int,
    user_id: int,
    task_update: schemas.TaskUpdate
):
    task = get_task(
        db=db,
        task_id=task_id,
        user_id=user_id
    )

    update_data = task_update.model_dump(
        exclude_unset=True
    )

    return task_repository.update_task(
        db=db,
        task=task,
        update_data=update_data
    )


# Delete Task
def delete_task(
    db: Session,
    task_id: int,
    user_id: int
):
    task = get_task(
        db=db,
        task_id=task_id,
        user_id=user_id
    )

    task_repository.soft_delete_task(
        db=db,
        task=task
    )

    return {
        "message": "Task deleted successfully"
    }