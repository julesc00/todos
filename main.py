
from fastapi import FastAPI

from database import Base, engine
from routers.auth import router as auth_router
from routers.todos import router as todos_router
from routers.users import router as users_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth_router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(todos_router, prefix="/api/v1/todos", tags=["Todos"])
app.include_router(users_router, prefix="/api/v1/users", tags=["Users"])
