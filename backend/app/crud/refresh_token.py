from sqlalchemy.orm import Session
from datetime import datetime
from app.models.user import RefreshToken
from app.schemas.auth import RefreshTokenCreate
from app.core.security import hash_refresh_token

def create_refresh_token(db: Session, token_data: RefreshTokenCreate) -> RefreshToken:
    db_token = RefreshToken(
        user_id=token_data.user_id,
        token_hash=token_data.token_hash,
        expires_at=token_data.expires_at,
        device_info=token_data.device_info,
        ip_address=token_data.ip_address,
        user_agent=token_data.user_agent
    )
    db.add(db_token)
    db.commit()
    db.refresh(db_token)
    return db_token

def get_refresh_token(db: Session, token: str) -> RefreshToken | None:
    token_hash = hash_refresh_token(token)
    return db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash,
        RefreshToken.revoked == False
    ).first()

def revoke_refresh_token(db: Session, token: str) -> bool:
    token_hash = hash_refresh_token(token)
    result = db.query(RefreshToken).filter(
        RefreshToken.token_hash == token_hash
    ).update({"revoked": True})
    db.commit()
    return result > 0

def revoke_all_user_tokens(db: Session, user_id: int) -> int:
    result = db.query(RefreshToken).filter(
        RefreshToken.user_id == user_id,
        RefreshToken.revoked == False
    ).update({"revoked": True})
    db.commit()
    return result

def clean_expired_tokens(db: Session) -> int:
    result = db.query(RefreshToken).filter(
        RefreshToken.expires_at < datetime.utcnow()
    ).delete()
    db.commit()
    return result
