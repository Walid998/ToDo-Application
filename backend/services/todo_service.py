from repositories.todo_repo import TodoRepository
from core.exceptions import TodoNotFoundException
from db.models.todo import TodoORM
from schemas.todo import TodoCreate, TodoUpdate
from sqlalchemy.ext.asyncio import AsyncSession

class TodoService:
    def __init__(self, repo: TodoRepository):
        self.repo = repo

    async def list(self, db: AsyncSession, user_id: int):
        return await self.repo.get_all(db, user_id)

    async def get(self, db: AsyncSession, todo_id: int, user_id: int):
        todo = await self.repo.get_by_id(db, todo_id, user_id)
        if not todo:
            raise TodoNotFoundException()
        return todo

    async def create(self, db: AsyncSession, data: TodoCreate, user_id: int):
        todo = TodoORM(**data.model_dump(), user_id=user_id)
        return await self.repo.create(db, todo)

    async def update(self, db: AsyncSession, todo_id: int, data: TodoUpdate, user_id: int):
        todo = await self.repo.get_by_id(db, todo_id, user_id)
        if not todo:
            raise TodoNotFoundException()

        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(todo, key, value)

        return await self.repo.update(db, todo)

    async def delete(self, db: AsyncSession, todo_id: int, user_id: int):
        todo = await self.repo.get_by_id(db, todo_id, user_id)
        if not todo:
            raise TodoNotFoundException()
        return await self.repo.delete(db, todo)
