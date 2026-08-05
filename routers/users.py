from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Response, status

from constants import ErrorMessages
from database import db_dependency
from models import User, UserRequest, UserResponse


router = APIRouter()


@router.get(path="/", status_code=status.HTTP_200_OK)
async def read_users(db: db_dependency):
    return db.query(User).all()


@router.post(path="/", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
async def create_user(db: db_dependency, user_request: UserRequest):
    user_model = User(
        username=user_request.username,
        email=user_request.email,
        firstname=user_request.firstname,
        lastname=user_request.lastname,
        hashed_password=user_request.password,
        is_active=True,
        role=user_request.role
    )
    db.add(user_model)
    db.commit()
    db.refresh(user_model)

    return user_model