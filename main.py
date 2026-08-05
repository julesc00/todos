from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path, Response
from sqlalchemy.orm import Session
from starlette import status

from database import engine, SessionLocal
from models import Base, Todo, TodoRequest


app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]


@app.get(path="/", status_code=status.HTTP_200_OK)
async def read_todos(db: db_dependency):
    return db.query(Todo).all()


@app.get(path="/todos/{todo_id}", status_code=status.HTTP_200_OK)
async def get_todo(db: db_dependency, todo_id: Annotated[int, Path(gt=0)]):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo:
        return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="[ERROR] Todo not found")


@app.post(path="/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(db: db_dependency, todo_request: TodoRequest):
    todo_model = Todo(**todo_request.model_dump())
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)

    return todo_model


@app.put(path="/todo/{todo_id}", status_code=status.HTTP_200_OK)
async def update_todo(db: db_dependency, todo_id: Annotated[int, Path(gt=0)], todo_request: TodoRequest):
    todo_model = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="[ERROR] Todo not found")

    for key, value in todo_request.model_dump().items():
        setattr(todo_model, key, value)

    db.commit()
    db.refresh(todo_model)

    return todo_model


@app.delete(path="/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(db: db_dependency, todo_id: Annotated[int, Path(gt=0)]):
    todo_model = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo_model:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="[ERROR] Todo not found")

    db.delete(todo_model)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

