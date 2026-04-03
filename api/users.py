from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from core.database import get_db
from models.user import User
from models.enums import RoleEnum
from schemas.user import UserResponse
from api.deps import get_current_user, require_admin

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserResponse)
def read_user_me(current_user: User = Depends(get_current_user)):
    """Get current logged in user profile."""
    return current_user

@router.get("/", response_model=List[UserResponse])
def read_users(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin) # <--- Only Admins can hit this!
):
    """Retrieve all users. Admin only."""
    users = db.query(User).offset(skip).limit(limit).all()
    return users

@router.patch("/{user_id}/role", response_model=UserResponse)
def update_user_role(
    user_id: str, 
    new_role: RoleEnum, 
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin) # <--- Only Admins can hit this!
):
    """Update a user's role. Admin only."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
        
    user.role = new_role
    db.commit()
    db.refresh(user)
    return user