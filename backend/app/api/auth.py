from fastapi import APIRouter, Depends, HTTPException, status, Request, Response
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import logging
from app.core.database import get_db
from app.core.security import (
    create_access_token, create_refresh_token, decode_token,
    verify_password, get_password_hash, verify_token_type,
    hash_refresh_token
)
from app.schemas.auth import LoginRequest, Token, RefreshTokenResponse, RefreshTokenCreate
from app.schemas.user import UserCreate, UserInDB
from app.crud import user as user_crud
from app.crud import refresh_token as refresh_token_crud
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["authentication"])
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

REFRESH_TOKEN_COOKIE_NAME = "refresh_token"
REFRESH_TOKEN_COOKIE_MAX_AGE = settings.REFRESH_TOKEN_EXPIRE_HOURS * 60 * 60

def set_refresh_token_cookie(response: Response, token: str, max_age: int = None):
    if max_age is None:
        max_age = REFRESH_TOKEN_COOKIE_MAX_AGE
    
    response.set_cookie(
        key=REFRESH_TOKEN_COOKIE_NAME,
        value=token,
        max_age=max_age,
        httponly=True,
        secure=False,
        samesite="lax",
        path="/",
    )

def clear_refresh_token_cookie(response: Response):
    response.delete_cookie(
        key=REFRESH_TOKEN_COOKIE_NAME,
        path="/",
    )

@router.get("/check")
def check_session(request: Request):
    """Verifica si hay una sesión activa (cookie)"""
    refresh_token = request.cookies.get(REFRESH_TOKEN_COOKIE_NAME)
    return {"has_session": refresh_token is not None}

@router.post("/register", response_model=UserInDB)
def register(user_data: dict, db: Session = Depends(get_db)):
    if user_crud.get_user_by_email(db, user_data.get("email")):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    if user_crud.get_user_by_username(db, user_data.get("username")):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken"
        )
    
    user = UserCreate(**user_data)
    db_user = user_crud.create_user(db, user)
    return db_user

@router.post("/login", response_model=Token)
def login(
    request: Request,
    response: Response,
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    user = user_crud.authenticate_user(db, login_data.email, login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is disabled"
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id), "user_id": user.id},
        expires_delta=access_token_expires
    )
    
    refresh_token_expires = timedelta(hours=settings.REFRESH_TOKEN_EXPIRE_HOURS)
    refresh_token, token_hash, expires_at = create_refresh_token(
        data={"user_id": user.id},
        expires_delta=refresh_token_expires
    )
    
    token_data = RefreshTokenCreate(
        user_id=user.id,
        token_hash=token_hash,
        expires_at=expires_at,
        device_info=request.headers.get("user-agent"),
        ip_address=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent")
    )
    refresh_token_crud.create_refresh_token(db, token_data)
    
    set_refresh_token_cookie(response, refresh_token)
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/refresh", response_model=RefreshTokenResponse)
def refresh_access_token(
    request: Request,
    response: Response,
    db: Session = Depends(get_db)
):
    refresh_token = request.cookies.get(REFRESH_TOKEN_COOKIE_NAME)
    
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    payload = decode_token(refresh_token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not verify_token_type(payload, "refresh"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token type",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    db_token = refresh_token_crud.get_refresh_token(db, refresh_token)
    if not db_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token not found or revoked",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    now = datetime.utcnow().replace(tzinfo=None)
    expires_at = db_token.expires_at.replace(tzinfo=None)
    
    if expires_at < now:
        refresh_token_crud.revoke_refresh_token(db, refresh_token)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    refresh_token_crud.revoke_refresh_token(db, refresh_token)
    
    user_id = db_token.user_id
    
    new_access_token = create_access_token(
        data={"sub": str(user_id), "user_id": user_id},
        expires_delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    
    new_refresh_token, new_token_hash, new_expires_at = create_refresh_token(
        data={"user_id": user_id},
        expires_delta=timedelta(hours=settings.REFRESH_TOKEN_EXPIRE_HOURS)
    )
    
    new_token_data = RefreshTokenCreate(
        user_id=user_id,
        token_hash=new_token_hash,
        expires_at=new_expires_at,
        device_info=request.headers.get("user-agent"),
        ip_address=request.client.host if request.client else None,
        user_agent=request.headers.get("user-agent")
    )
    refresh_token_crud.create_refresh_token(db, new_token_data)
    
    set_refresh_token_cookie(response, new_refresh_token)
    
    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }

@router.post("/logout")
def logout(
    request: Request,
    response: Response,
    db: Session = Depends(get_db)
):
    refresh_token = request.cookies.get(REFRESH_TOKEN_COOKIE_NAME)
    if refresh_token:
        refresh_token_crud.revoke_refresh_token(db, refresh_token)
    
    clear_refresh_token_cookie(response)
    return {"message": "Successfully logged out"}

@router.get("/me", response_model=UserInDB)
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    payload = decode_token(token)
    if not payload or not verify_token_type(payload, "access"):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id = payload.get("user_id")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = user_crud.get_user_by_id(db, user_id)
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found or inactive"
        )
    
    return user
