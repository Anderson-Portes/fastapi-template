from posixpath import join
from typing import List
from fastapi import Depends
from sqlmodel import Session
from datetime import datetime
from .users_model import User
from app.libs.db import get_session
from app.modules.permissions.permissions_model import Permission
from app.modules.role_permissions.role_permissions_model import RolePermission
from app.modules.roles.roles_model import Role


class UsersRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_all(self) -> List[User]:
        return self.db.query(User).all()

    def find_by_id(self, id: int) -> User | None:
        user = self.db.query(User).filter(User.id == id).first()
        return user

    def find_by_email(self, email: str) -> User | None:
        user = self.db.query(User).filter(User.email == email).first()
        return user

    def create(self, user: User) -> User:
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def update(self, id: int, update_user: User) -> User:
        user = self.find_by_id(id)
        user.name = update_user.name
        user.email = update_user.email
        user.password = update_user.password
        user.role_id = update_user.role_id
        user.updated_at = datetime.now()
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def delete(self, id: int) -> bool:
        user = self.find_by_id(id)
        self.db.delete(user)
        self.db.commit()
        return True

    def check_user_permission_by_name(self, user_id: int, permission_name: str) -> bool:
        result = (
            self.db.query(Permission)
            .join(RolePermission, RolePermission.permission_id == Permission.id)
            .join(Role, Role.id == RolePermission.role_id == Role.id)
            .join(User, User.role_id == Role.id)
            .filter(Permission.name == permission_name, User.id == user_id)
            .first()
        )
        has_permission = result is not None
        return has_permission


def get_users_repository(db: Session = Depends(get_session)) -> UsersRepository:
    return UsersRepository(db)
