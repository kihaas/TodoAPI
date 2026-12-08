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

    model_config = {"from_attributes": True}
