from fastapi import APIRouter, Depends, HTTPException, status

from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import schemas
from app.schemas.todo import TodoCreate, TodoResponse, TodoUpdate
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

@router.put("/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: int, db: Session = Depends(get_db)):
    stmt = select(Todo).where(Todo.id == todo_id)
    result = db.execute(stmt)
    db_todo = result.scalars().first()

    if db_todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Задача с id {todo_id} не найдена")

    return db_todo


@router.put("/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: int, todo_update: TodoUpdate, db: Session = Depends(get_db)):
    stmt = select(Todo).where(Todo.id == todo_id)
    db_todo = db.execute(stmt).scalars().first()

    if db_todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Задача не найдена")

    update_data = todo_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_todo, field, value)

    db.commit()
    db.refresh(db_todo)

    return db_todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    stmt = select(Todo).where(Todo.id == todo_id)
    db_todo = db.execute(stmt).scalars().first()

    if db_todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Задача не найдена")

    db.delete(db_todo)
    db.commit()

    return None


# result = [(🍎,), (🍎,), (🍎,)]     ← коробки
# с
# яблоками
#
# .scalars() =  «вынуть
# яблоки
# из
# коробок»  →  🍎, 🍎, 🍎 (пока в мешке-итераторе) из кортежа в объекты
#
# .all() =  «высыпать
# мешок
# в
# список»   →  [🍎, 🍎, 🍎]
