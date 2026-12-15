from fastapi import APIRouter, Depends, HTTPException, status

from pydantic import BaseModel

from app import schemas
from app.schemas.todo import TodoCreate, TodoResponse

router = APIRouter(prefix="/todos", tags=["todos"])

@router.get("/", response_model=list[TodoResponse])
async def get_todo():
    return {"id": 1, "title": "Тест", "description": "Проверка", "is_completed": False}

@router.post("/", response_model=TodoResponse)#ответ этой функции будет выглядеть как TodoResponse
async def create_todo(todo: TodoCreate):
    data = todo.model_dump() #преобразовали в словарь
    data["id"] = 1
    return TodoResponse(**data)


