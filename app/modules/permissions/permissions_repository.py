from typing import List
from sqlmodel import Session
from datetime import datetime
from app.libs.db import get_session
from .permissions_model import Permission
from fastapi import Depends, HTTPException


class PermissionsRepository:
    def __init__(self, db):
        self.db = db

    def find_all(self) -> List[Permission]:
        return self.db.query(Permission).all()

    def find_by_id(self, id: int) -> Permission | None:
        permission = self.db.query(Permission).filter(Permission.id == id).first()
        return permission

    def create(self, permission: Permission) -> Permission:
        self.db.add(permission)
        self.db.commit()
        self.db.refresh(permission)
        return permission

    def update(self, id: int, permission: Permission) -> Permission:
        existing_permission = self.find_by_id(id)
        existing_permission.name = permission.name
        existing_permission.updated_at = datetime.now()
        self.db.add(existing_permission)
        self.db.commit()
        self.db.refresh(existing_permission)
        return existing_permission

    def delete(self, id: int) -> bool:
        existing_permission = self.find_by_id(id)
        self.db.delete(existing_permission)
        self.db.commit()
        return True


def get_permissions_repository(
    db: Session = Depends(get_session),
) -> PermissionsRepository:
    return PermissionsRepository(db)
