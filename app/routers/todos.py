from fastapi import APIRouter, Depends, HTTPException, status

from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import schemas
from app.schemas.todo import TodoCreate, TodoResponse
from app.db.database import get_db
from app.models.todo import Todo


router = APIRouter(prefix="/todos", tags=["todos"])

@router.get("/", response_model=list[TodoResponse])
async def get_todos(db: Session = Depends(get_db)):
    stmt = select(Todo)
    result = db.execute(stmt)
    todos = result.scalars().all()
    return todos

@router.post("/", response_model=TodoResponse, status_code=201)#ответ этой функции будет выглядеть как TodoResponse
async def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    data = todo.model_dump() #преобразовали в словарь
    data["id"] = 1
    return TodoResponse(**data)


# result = [(🍎,), (🍎,), (🍎,)]     ← коробки
# с
# яблоками
#
# .scalars() =  «вынуть
# яблоки
# из
# коробок»  →  🍎, 🍎, 🍎 (пока в мешке-итераторе)
#
# .all() =  «высыпать
# мешок
# в
# список»   →  [🍎, 🍎, 🍎]
