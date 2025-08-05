from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from .db.session import get_db
from .core.security import verify_token, get_current_user
from .models import User

def get_current_active_user(token: str = Depends(verify_token), db: Session = Depends(get_db)) -> User:
    user = get_current_user(token)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    return user