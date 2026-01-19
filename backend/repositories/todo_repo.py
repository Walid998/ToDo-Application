from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from db.models.todo import TodoORM

class TodoRepository:

    async def get_all(self, db: AsyncSession, user_id: int):
        result = await db.execute(select(TodoORM).where(TodoORM.user_id == user_id))
        return result.scalars().all()

    async def get_by_id(self, db: AsyncSession, todo_id: int, user_id: int):
        result = await db.execute(
            select(TodoORM).where(TodoORM.id == todo_id, TodoORM.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, db: AsyncSession, todo: TodoORM):
        db.add(todo)
        await db.commit()
        await db.refresh(todo)
        return todo

    async def update(self, db: AsyncSession, todo: TodoORM):
        db.add(todo)
        await db.commit()
        await db.refresh(todo)
        return todo

    async def delete(self, db: AsyncSession, todo: TodoORM):
        await db.delete(todo)
        await db.commit()