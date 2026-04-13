from typing import List
from fastapi import Depends
from sqlmodel import Session
from datetime import datetime
from .roles_model import Role
from fastapi import HTTPException
from app.libs.db import get_session


class RolesRepository:
    def __init__(self, db):
        self.db = db

    def find_all(self) -> List[Role]:
        return self.db.query(Role).all()

    def find_by_id(self, id: int) -> Role | None:
        role = self.db.query(Role).filter(Role.id == id).first()
        return role

    def find_by_name(self, name: str) -> Role | None:
        role = self.db.query(Role).filter(Role.name == name).first()
        return role

    def create(self, role: Role) -> Role:
        self.db.add(role)
        self.db.commit()
        self.db.refresh(role)
        return role

    def update(self, id: int, update_role: Role) -> Role:
        role = self.find_by_id(id)
        role.name = update_role.name
        role.updated_at = datetime.now()
        self.db.add(role)
        self.db.commit()
        self.db.refresh(role)
        return role

    def delete(self, id: int) -> bool:
        role = self.find_by_id(id)
        self.db.delete(role)
        self.db.commit()
        return True


def get_roles_repository(db: Session = Depends(get_session)):
    return RolesRepository(db)
