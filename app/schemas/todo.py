from pydantic import BaseModel, Field

class TodoCreate(BaseModel):
    title: str
    description: str | None = None
    is_completed: bool = Field(default=False)

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str | None
    is_completed: bool = Field(default=False)

    model_config = {"from_attributes": True} #Он говорит Pydantic буквально:
    # «если тебе дали не словарь, а объект — не ругайся, читай поля через getattr(obj, "id"), а не через obj["id"]».

class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    is_completed: bool | None = None


