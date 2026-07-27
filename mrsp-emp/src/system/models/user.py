'''
Database model for 'users' table in the database
'''

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime

from src.system.database import Base

class User(Base):
    __tablename__ = "users"

    # Columns for user DB
    account_id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    institution_id = Column(String, nullable=True, index=True) # Student ID or employee id, optional at signup
    college = Column(String, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=False, default="Participant")

    created_at = Column(DateTime, default=datetime.now)
    deleted_at = Column(DateTime, nullable=True)  # soft-delete

    # events / registrations relationships go here once those models exist
