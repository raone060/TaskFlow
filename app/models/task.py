from pydantic import BaseModel, Field


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str = ""


class Task(TaskCreate):
    id: int
    completed: bool = False


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str
    completed: bool


class TaskPatch(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )
    description: str | None = None
    completed: bool | None = None