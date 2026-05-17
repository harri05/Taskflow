from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app import schemas, models
from app.database import get_db
from app.auth import get_current_admin_user
from app.services import admin_service

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.get("/stats", response_model=schemas.AdminStats)
def admin_stats(
    admin_user: models.User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    return admin_service.get_admin_stats(db)


@router.get(
    "/users/task-stats",
    response_model=list[schemas.UserTaskStats]
)
def user_task_stats(
    admin_user: models.User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    return admin_service.get_user_task_stats(db)