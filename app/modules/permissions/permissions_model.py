from typing import List
from datetime import datetime
from sqlalchemy.sql import func
from sqlalchemy import Column, DateTime
from sqlmodel import SQLModel, Field, Relationship
from app.modules.role_permissions.role_permissions_model import RolePermission


class Permission(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    created_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True), server_default=func.now(), nullable=False
        )
    )
    updated_at: datetime = Field(
        sa_column=Column(
            DateTime(timezone=True),
            server_default=func.now(),
            onupdate=func.now(),
            nullable=False,
        )
    )
    roles: List["Role"] = Relationship(
        back_populates="permissions", link_model=RolePermission
    )
