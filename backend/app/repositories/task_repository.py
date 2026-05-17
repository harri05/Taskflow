from datetime import datetime

from sqlalchemy.orm import Session
from sqlalchemy import or_, desc
from app import models


def create_task(
    db: Session,
    task_data: dict
):
    new_task = models.Task(
        **task_data,
        created_at=datetime.utcnow()
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


def get_tasks(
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
    query = db.query(models.Task).filter(
        models.Task.owner_id == user_id,
        models.Task.is_deleted.is_(False)
    )

    if search:
        query = query.filter(
            or_(
                models.Task.title.ilike(f"%{search}%"),
                models.Task.description.ilike(f"%{search}%")
            )
        )

    if status:
        query = query.filter(models.Task.status == status)

    if due_date:
        query = query.filter(models.Task.due_date <= due_date)

    sort_column = getattr(models.Task, sort_by)

    if order == "desc":
        query = query.order_by(desc(sort_column))
    else:
        query = query.order_by(sort_column)

    return query.offset(skip).limit(limit).all()


def get_task_by_id(db: Session, task_id: int, user_id: int):
    return db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.owner_id == user_id,
        models.Task.is_deleted.is_(False)
    ).first()


def update_task(db: Session, task, update_data: dict):
    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)

    return task


def soft_delete_task(db: Session, task):
    task.is_deleted = True
    db.commit()