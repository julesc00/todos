from typing import Annotated

from fastapi import APIRouter, HTTPException, Path, Response, status

from constants import ErrorMessages
from database import db_dependency
from models import Todo, TodoRequest, TodoResponse


router = APIRouter()


@router.get(path="/", status_code=status.HTTP_200_OK)
async def read_todos(db: db_dependency):
    return db.query(Todo).all()


@router.get(path="/{todo_id}", status_code=status.HTTP_200_OK, response_model=TodoResponse)
async def get_todo(db: db_dependency, todo_id: Annotated[int, Path(gt=0)]):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo:
        return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=ErrorMessages.TODO_NOT_FOUND)


@router.post(path="/", status_code=status.HTTP_201_CREATED, response_model=TodoResponse)
async def create_todo(db: db_dependency, todo_request: TodoRequest):
    todo_model = Todo(**todo_request.model_dump())
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)

    return todo_model


@router.put(path="/{todo_id}", status_code=status.HTTP_200_OK, response_model=TodoResponse)
async def update_todo(db: db_dependency, todo_id: Annotated[int, Path(gt=0)], todo_request: TodoRequest):
    todo_model = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=ErrorMessages.TODO_NOT_FOUND)

    for key, value in todo_request.model_dump().items():
        setattr(todo_model, key, value)

    db.commit()
    db.refresh(todo_model)

    return todo_model


@router.delete(path="/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(db: db_dependency, todo_id: Annotated[int, Path(gt=0)]):
    todo_model = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=ErrorMessages.TODO_NOT_FOUND)

    db.delete(todo_model)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)