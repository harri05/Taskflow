from sqlalchemy.orm import Session
from app import models
from sqlalchemy import or_

def get_user_by_email(
    db: Session,
    email: str
):
    return db.query(models.User).filter(
        models.User.email == email
    ).first()

def get_user_by_username(
    db: Session,
    username: str
):
    return db.query(models.User).filter(
        models.User.username == username
    ).first()   

def get_user_by_username_or_email(db: Session, username_or_email: str):
    return db.query(models.User).filter(
        or_(
            models.User.username == username_or_email,
            models.User.email == username_or_email
        )
    ).first()

def create_user(
    db: Session,
    user_data
):
    new_user = models.User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=user_data.hashed_password,
        full_name=user_data.full_name
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user