from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.user import UserLogin, UserCreate, Token, RefreshTokenRequest, AccessToken
from db.database import get_db
from api.deps import get_auth_service, get_current_user_id
from core.exceptions import InvalidCredentials, UserAlreadyExists, InvalidRefreshToken

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/login", response_model=Token)
async def login(
    data: UserLogin,
    db: AsyncSession = Depends(get_db),
    auth=Depends(get_auth_service)
):
    """Authenticate user and return access + refresh tokens."""
    try:
        tokens = await auth.login(db, data.email, data.password)
        return {**tokens, "token_type": "bearer"}
    except InvalidCredentials:
        raise HTTPException(status_code=401, detail="Invalid credentials")


@router.post("/signup", response_model=Token, status_code=201)
async def signup(
    data: UserCreate,
    db: AsyncSession = Depends(get_db),
    auth=Depends(get_auth_service)
):
    """Register a new user and return access + refresh tokens."""
    try:
        tokens = await auth.signup(db, data.email, data.password)
        return {**tokens, "token_type": "bearer"}
    except UserAlreadyExists:
        raise HTTPException(status_code=400, detail="User already exists")


@router.post("/refresh", response_model=AccessToken)
async def refresh_token(
    data: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db),
    auth=Depends(get_auth_service)
):
    """Get a new access token using a valid refresh token."""
    try:
        access_token = await auth.refresh(db, data.refresh_token)
        return {"access_token": access_token, "token_type": "bearer"}
    except InvalidRefreshToken:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")


@router.post("/logout", status_code=204)
async def logout(
    data: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db),
    auth=Depends(get_auth_service)
):
    """Logout from current device by revoking the refresh token."""
    await auth.logout(db, data.refresh_token)
    return None


@router.post("/logout-all", status_code=204)
async def logout_all(
    db: AsyncSession = Depends(get_db),
    auth=Depends(get_auth_service),
    current_user_id: int = Depends(get_current_user_id)
):
    """Logout from all devices by revoking all refresh tokens for the user."""
    await auth.logout_all(db, current_user_id)
    return None
