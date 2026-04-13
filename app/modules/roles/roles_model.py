from typing import List
from datetime import datetime
from sqlalchemy.sql import func
from sqlalchemy import Column, DateTime
from sqlmodel import SQLModel, Field, Relationship
from app.modules.role_permissions.role_permissions_model import RolePermission


class Role(SQLModel, table=True):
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
    users: List["User"] = Relationship(back_populates="role")
    permissions: List["Permission"] = Relationship(
        back_populates="roles", link_model=RolePermission
    )
