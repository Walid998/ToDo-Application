from repositories.user_repo import UserRepository
from repositories.refresh_token_repo import RefreshTokenRepository
from core.exceptions import InvalidCredentials, UserAlreadyExists, InvalidRefreshToken
from core.security import verify_password, hash_password, create_access_token, create_refresh_token
from db.models.user import UserORM
from db.models.refresh_token import RefreshTokenORM
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime


class AuthService:
    def __init__(self, user_repo: UserRepository, refresh_token_repo: RefreshTokenRepository):
        self.user_repo = user_repo
        self.refresh_token_repo = refresh_token_repo

    async def _create_tokens(self, db: AsyncSession, user_id: int) -> dict:
        """Create both access and refresh tokens for a user."""
        access_token = create_access_token({"sub": str(user_id)})
        refresh_token, expires_at = create_refresh_token()
        
        # Store refresh token in database
        token_record = RefreshTokenORM(
            token=refresh_token,
            user_id=user_id,
            expires_at=expires_at
        )
        await self.refresh_token_repo.create(db, token_record)
        
        return {
            "access_token": access_token,
            "refresh_token": refresh_token
        }

    async def signup(self, db: AsyncSession, email: str, password: str) -> dict:
        if await self.user_repo.get_by_email(db, email):
            raise UserAlreadyExists()
        user = UserORM(email=email, hashed_password=hash_password(password))
        user = await self.user_repo.create(db, user)
        return await self._create_tokens(db, user.id)

    async def login(self, db: AsyncSession, email: str, password: str) -> dict:
        user = await self.user_repo.get_by_email(db, email)
        if not user or not verify_password(password, user.hashed_password):
            raise InvalidCredentials()
        return await self._create_tokens(db, user.id)

    async def refresh(self, db: AsyncSession, refresh_token: str) -> str:
        """Validate refresh token and return new access token."""
        token_record = await self.refresh_token_repo.get_by_token(db, refresh_token)
        
        if not token_record:
            raise InvalidRefreshToken()
        
        if token_record.expires_at < datetime.utcnow():
            # Token expired, revoke it
            await self.refresh_token_repo.revoke(db, refresh_token)
            raise InvalidRefreshToken()
        
        # Create new access token
        return create_access_token({"sub": str(token_record.user_id)})

    async def logout(self, db: AsyncSession, refresh_token: str) -> bool:
        """Revoke a refresh token (logout from current device)."""
        return await self.refresh_token_repo.revoke(db, refresh_token)

    async def logout_all(self, db: AsyncSession, user_id: int) -> int:
        """Revoke all refresh tokens for a user (logout from all devices)."""
        return await self.refresh_token_repo.revoke_all_for_user(db, user_id)
