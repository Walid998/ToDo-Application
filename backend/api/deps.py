from services.todo_service import TodoService
from repositories.todo_repo import TodoRepository
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from core.security import SECRET_KEY, ALGORITHM
from services.auth_service import AuthService
from repositories.user_repo import UserRepository
from repositories.refresh_token_repo import RefreshTokenRepository


def get_todo_service() -> TodoService:
    return TodoService(TodoRepository())


def get_auth_service() -> AuthService:
    return AuthService(UserRepository(), RefreshTokenRepository())


bearer_scheme = HTTPBearer()


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme)) -> int:
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return int(payload["sub"])
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
