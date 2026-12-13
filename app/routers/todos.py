from fastapi import APIRouter, Depends, HTTPException, status

from app import schemas
from app.schemas.todo import TodoCreate, TodoResponse

router = APIRouter(prefix="/todos", tags=["todos"])

@router.get("/")
async def create_todo(todo: schemas.TodoResponse):
    return {"id": 1, "title": "Тест", "description": "Проверка", "is_completed": False}

@router.post("/", response_model=[TodoResponse])
async def todos(todo: schemas.TodoCreate):
    schemas.T