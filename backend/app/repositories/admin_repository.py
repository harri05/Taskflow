from sqlalchemy.orm import Session
from app import models


def get_total_users(db: Session):
    return db.query(models.User).count()


def get_total_tasks(db: Session):
    return db.query(models.Task).filter(
        models.Task.is_deleted.is_(False)
    ).count()


def get_completed_tasks(db: Session):
    return db.query(models.Task).filter(
        models.Task.status == "completed",
        models.Task.is_deleted.is_(False)
    ).count()


def get_pending_tasks(db: Session):
    return db.query(models.Task).filter(
        models.Task.status != "completed",
        models.Task.is_deleted.is_(False)
    ).count()


def get_deleted_tasks(db: Session):
    return db.query(models.Task).filter(
        models.Task.is_deleted.is_(True)
    ).count()


def get_all_users(db: Session):
    return db.query(models.User).all()


def get_user_task_count(db: Session, user_id: int):
    return db.query(models.Task).filter(
        models.Task.owner_id == user_id,
        models.Task.is_deleted.is_(False)
    ).count()


def get_user_completed_task_count(db: Session, user_id: int):
    return db.query(models.Task).filter(
        models.Task.owner_id == user_id,
        models.Task.status == "completed",
        models.Task.is_deleted.is_(False)
    ).count()


def get_user_pending_task_count(db: Session, user_id: int):
    return db.query(models.Task).filter(
        models.Task.owner_id == user_id,
        models.Task.status != "completed",
        models.Task.is_deleted.is_(False)
    ).count()