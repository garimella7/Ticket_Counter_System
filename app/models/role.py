from sqlalchemy import Boolean, Column, DateTime, Integer, NVARCHAR
from sqlalchemy.sql import func

from app.database.base import Base


class Role(Base):
    __tablename__ = "roles"

    RoleId = Column(Integer, primary_key=True, index=True)
    RoleName = Column(NVARCHAR(100), nullable=False, unique=True)
    Description = Column(NVARCHAR(500), nullable=True)

    IsActive = Column(Boolean, default=True, nullable=False)

    CreatedAt = Column(
        DateTime,
        server_default=func.now(),
        nullable=False
    )

    UpdatedAt = Column(
        DateTime,
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )