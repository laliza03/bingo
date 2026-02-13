from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid as uuid_pkg
from sqlalchemy.dialects import postgresql

class User(SQLModel, table=True):
    __tablename__ = "profiles"

    id: uuid_pkg.UUID = Field(
        default_factory=uuid_pkg.uuid4,
        primary_key=True,
        sa_type=postgresql.UUID(as_uuid=True)
    )
    email: str
    password: Optional[str] = None
    created_at: Optional[datetime] = Field(
        default_factory=datetime.utcnow,
        nullable=False
    )
