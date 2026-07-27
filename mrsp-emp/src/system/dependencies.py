'''
Shared FastAPI dependencies.
'''

from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session

from src.system.database import get_db
from src.system.models.user import User


def get_current_user(request: Request, db: Session = Depends(get_db)) -> User:
    account_id = request.session.get("account_id")
    if not account_id:
        raise HTTPException(status_code=401, detail="Not authenticated")

    user = db.query(User).filter(User.account_id == account_id).first()

    # Cookie outlived the account, or it was disabled since sign-in.
    if user is None or user.deleted_at is not None:
        request.session.clear()
        raise HTTPException(status_code=401, detail="Not authenticated")

    return user
