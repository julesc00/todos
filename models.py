from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Boolean, Column, Integer, String

from database import Base


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    priority = Column(Integer)
    complete = Column(Boolean, default=False)


class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool = Field(default=False)


class TodoResponse(TodoRequest):
    """Inherited from TodoRequest to avoid field duplication."""
    id: int

    model_config = ConfigDict(from_attributes=True)
