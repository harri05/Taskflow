from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from datetime import datetime
from typing import Literal

from app import schemas, models
from app.database import get_db
from app.auth import get_current_user
from app.services import task_service

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


# Create Task
@router.post("/", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return task_service.create_task(
        db=db,
        task=task,
        user_id=current_user.id
    )


# List/Search/Filter/Sort Tasks
@router.get("/", response_model=list[schemas.TaskResponse])
def list_tasks(
    search: str | None = None,
    status: Literal["pending", "in_progress", "completed"] | None = None,
    due_date: datetime | None = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    sort_by: str = "created_at",
    order: str = "asc",
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return task_service.list_tasks(
        db=db,
        user_id=current_user.id,
        search=search,
        status=status,
        due_date=due_date,
        skip=skip,
        limit=limit,
        sort_by=sort_by,
        order=order
    )


# Get Single Task
@router.get("/{task_id}", response_model=schemas.TaskResponse)
def get_task(
    task_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return task_service.get_task(
        db=db,
        task_id=task_id,
        user_id=current_user.id
    )


# Update Task
@router.put("/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task_update: schemas.TaskUpdate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return task_service.update_task(
        db=db,
        task_id=task_id,
        user_id=current_user.id,
        task_update=task_update
    )


# Delete Task
@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
def delete_task(
    task_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return task_service.delete_task(
        db=db,
        task_id=task_id,
        user_id=current_user.id
    )