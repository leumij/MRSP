"""
Thin route handlers. They:
  1. Accept input validated by a Pydantic SCHEMA
  2. Call a SERVICE to do the actual work
  3. Return a response shaped by another SCHEMA
"""

from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from src.system.database import get_db
from src.system.dependencies import get_current_user
from src.system.models.user import User
from src.system.schemas.user import UserCreate, UserLogin, UserResponse  # Pydantic schemas
from src.system.services import user_service                   # business logic

router = APIRouter(prefix="/api/auth", tags=["auth"])


# ── Sign up ──────────────────────────────────────────────────────────
@router.post("/signup", response_model=UserResponse)
def signup(payload: UserCreate, db: Session = Depends(get_db)):
    """
    The full flow:
      1. FastAPI auto-validates the request body against UserCreate (schema)
         if email is missing or malformed, the client gets a 422 before
           this function even runs.
      2. user_service checks uniqueness, hashes the password, creates a
         User row (model), and commits it.
      3. We return the ORM object, and response_model=UserResponse strips
         out password_hash/deleted_at automatically.
    """
    existing = user_service.get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    user = user_service.create_user(db, payload)
    return user


# ── Sign in ──────────────────────────────────────────────────────────
@router.post("/login")
def login(payload: UserLogin, request: Request, db: Session = Depends(get_db)):
    """
    Wrong password and unknown email must fail identically — anything more
    specific tells an attacker which emails are registered.
    """
    user = user_service.authenticate(db, payload.email, payload.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    # Only the id goes in the cookie; the user is re-read per request so a role
    # change or soft-delete takes effect immediately.
    request.session["account_id"] = user.account_id
    request.session["role"] = user.role

    return {"role": user.role}


# ── Sign out ─────────────────────────────────────────────────────────
@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return {"ok": True}


# ── Current user ─────────────────────────────────────────────────────
@router.get("/me", response_model=UserResponse)
def me(user: User = Depends(get_current_user)):
    return user