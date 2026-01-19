from typing import Optional
from pydantic import BaseModel, Field
from core.enums import Priority

    
class TodoBase(BaseModel):
    title: str = Field(..., example="Buy groceries")
    description: Optional[str] = Field(None, example="Milk, Bread, Eggs")
    priority: Priority = Field(Priority.MEDIUM, example="medium")
    completed: bool = Field(False, example=False)

class Todo(TodoBase):
    id: int = Field(..., example=1)
    user_id: int = Field(..., example=1)

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(None, example="Buy groceries")
    description: Optional[str] = Field(None, example="Milk, Bread, Eggs")
    priority: Optional[Priority] = Field(None, example="medium")
    completed: Optional[bool] = Field(None, example=False)