'''
User business logic. Routes stay thin and call into here.
'''

from sqlalchemy.orm import Session

from src.system.core.security import hash_password, verify_password
from src.system.models.user import User
from src.system.schemas.user import UserCreate

# Compared against when no user matches, so a bad email costs the same time as a
# bad password. Without it, response timing reveals which emails are registered.
_DUMMY_HASH = hash_password("dummy-password")


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()

# SIGNUP: Create user
def create_user(db: Session, payload: UserCreate) -> User:
    user = User(
        full_name=payload.full_name,
        email=payload.email,
        institution_id=payload.institution_id,
        college=payload.college,
        password_hash=hash_password(payload.password),
        role=payload.role,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user

# LOGIN: Authentication of the user
def authenticate(db: Session, email: str, password: str) -> User | None:
    user = get_user_by_email(db, email)
    if user is None:
        verify_password(password, _DUMMY_HASH)
        return None
    if user.deleted_at is not None:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user
