from datetime import datetime, timedelta
from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app import models, schemas
from app.auth import (
    hash_password,
    verify_password,
    create_access_token
)
from app.repositories import user_repository as auth_repository


def register_user(db: Session, user: schemas.UserCreate):
    existing_email = auth_repository.get_user_by_email(db, user.email)
    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    existing_username = auth_repository.get_user_by_username(db, user.username)
    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="Username already taken"
        )

    new_user = models.User(
        email=user.email,
        username=user.username,
        hashed_password=hash_password(user.password),
        full_name=user.full_name,
        created_at=datetime.utcnow()
    )

    return auth_repository.create_user(db, new_user)


def login_user(db: Session, form_data):
    user = auth_repository.get_user_by_username_or_email(
        db,
        form_data.username
    )

    if not user:
        raise HTTPException(
            status_code=400,
            detail="Invalid credentials"
        )

    if not verify_password(
        form_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid credentials"
        )

    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=timedelta(hours=2)
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }