from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from db.models.refresh_token import RefreshTokenORM


class RefreshTokenRepository:
    async def create(self, db: AsyncSession, refresh_token: RefreshTokenORM) -> RefreshTokenORM:
        db.add(refresh_token)
        await db.commit()
        await db.refresh(refresh_token)
        return refresh_token

    async def get_by_token(self, db: AsyncSession, token: str) -> RefreshTokenORM | None:
        result = await db.execute(
            select(RefreshTokenORM).where(
                RefreshTokenORM.token == token,
                RefreshTokenORM.revoked == False
            )
        )
        return result.scalar_one_or_none()

    async def revoke(self, db: AsyncSession, token: str) -> bool:
        result = await db.execute(
            update(RefreshTokenORM)
            .where(RefreshTokenORM.token == token)
            .values(revoked=True)
        )
        await db.commit()
        return result.rowcount > 0

    async def revoke_all_for_user(self, db: AsyncSession, user_id: int) -> int:
        """Revoke all refresh tokens for a user (logout from all devices)"""
        result = await db.execute(
            update(RefreshTokenORM)
            .where(RefreshTokenORM.user_id == user_id, RefreshTokenORM.revoked == False)
            .values(revoked=True)
        )
        await db.commit()
        return result.rowcount

