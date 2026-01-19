from core.exceptions import TodoNotFoundException
from schemas.todo import Todo, TodoCreate, TodoUpdate
from fastapi import HTTPException, APIRouter, Depends
from api.deps import get_todo_service, get_current_user_id
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db

router = APIRouter(prefix="/todos", tags=["todos"])


@router.get("", response_model=list[Todo])
async def get_todos(
        skip: int = 0, 
        limit: int = 10, 
        db: AsyncSession = Depends(get_db), 
        todo_service=Depends(get_todo_service), 
        current_user_id: int = Depends(get_current_user_id)
    ):
    return await todo_service.list(db, current_user_id)


@router.get("/{todo_id}", response_model=Todo)
async def get_todo(
        todo_id: int, 
        db: AsyncSession = Depends(get_db), 
        todo_service=Depends(get_todo_service), 
        current_user_id: int = Depends(get_current_user_id)
    ):
    return await todo_service.get(db, todo_id, current_user_id)
    # exception handled in main.py as a global exception


@router.post("", response_model=Todo, status_code=201)
async def create_todo(
        todo: TodoCreate, 
        db: AsyncSession = Depends(get_db), 
        todo_service=Depends(get_todo_service), 
        current_user_id: int = Depends(get_current_user_id)
    ):
    return await todo_service.create(db, todo, current_user_id)


@router.patch("/{todo_id}", response_model=Todo)
async def update_todo(
        todo_id: int, 
        todo_update: TodoUpdate, 
        db: AsyncSession = Depends(get_db), 
        todo_service=Depends(get_todo_service), 
        current_user_id: int = Depends(get_current_user_id)
    ):
    return await todo_service.update(db, todo_id, todo_update, current_user_id)
    


@router.delete("/{todo_id}", status_code=204)
async def delete_todo(
        todo_id: int, 
        db: AsyncSession = Depends(get_db), 
        todo_service=Depends(get_todo_service), 
        current_user_id: int = Depends(get_current_user_id)
    ):
    try:
        return await todo_service.delete(db, todo_id, current_user_id)
    except TodoNotFoundException:
        # override the global exception
        raise HTTPException(status_code=404, detail=f"Todo {todo_id} is not found")
