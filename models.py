
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

from database import Base


def get_uuid_column():
    return Column(String, primary_key=True, index=True, default=lambda: str(uuid4()))
        # Fallback to String for SQLite



class User(Base):
    __tablename__ = "users"

    id = get_uuid_column()
    username = Column(String, unique=True)
    email = Column(String, unique=True)
    firstname = Column(String)
    lastname = Column(String)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(String)


class UserRequest(BaseModel):
    username: str = Field(..., min_length=3)
    email: str = Field(...)
    firstname: str = Field(..., min_length=3)
    lastname: str = Field(..., min_length=3)
    password: str = Field(...)
    is_active: bool = Field(default=True)
    role: str = Field(min_length=3)


class UserResponse(UserRequest):
    id: str

    model_config = ConfigDict(from_attributes=True)


class Todo(Base):
    __tablename__ = "todos"

    id = get_uuid_column()
    title = Column(String, index=True)
    description = Column(String)
    priority = Column(Integer)
    complete = Column(Boolean, default=False)
    owner_id = Column(String, ForeignKey("users.id"))


class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool = Field(default=False)


class TodoResponse(TodoRequest):
    """Inherited from TodoRequest to avoid field duplication."""
    id: str

    model_config = ConfigDict(from_attributes=True)
