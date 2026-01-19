from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from db.models.user import UserORM

class UserRepository:
    async def get_by_email(self, db: AsyncSession, email: str):
        result = await db.execute(
            select(UserORM).where(UserORM.email == email)
        )
        return result.scalar_one_or_none()

    async def create(self, db: AsyncSession, user: UserORM):
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user