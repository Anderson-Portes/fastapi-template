from typing import List
from .users_model import User
from fastapi import APIRouter, Depends
from app.modules.users.dto.create_user_dto import CreateUserDto
from app.modules.users.dto.update_user_dto import UpdateUserDto
from app.modules.users.users_service import get_users_service, UsersService
from app.modules.auth.guards.authenticated_guard import (
    get_authenticated_guard_as_dependency,
)

users_router = APIRouter(prefix="/api/users", tags=["Users"])


@users_router.get("/", response_model=List[User])
def find_all(
    users_service: UsersService = Depends(get_users_service),
    authenticated_guard=get_authenticated_guard_as_dependency("list users"),
):
    return users_service.find_all()


@users_router.get("/{id}", response_model=User)
def find_by_id(
    id: int,
    users_service: UsersService = Depends(get_users_service),
    authenticated_guard=get_authenticated_guard_as_dependency("find users"),
):
    return users_service.find_by_id(id)


@users_router.post("/", response_model=User)
def create(
    create_user_dto: CreateUserDto,
    users_service: UsersService = Depends(get_users_service),
    authenticated_guard=get_authenticated_guard_as_dependency("create users"),
):
    return users_service.create(create_user_dto)


@users_router.put("/{id}", response_model=User)
def update(
    id: int,
    update_user_dto: UpdateUserDto,
    users_service: UsersService = Depends(get_users_service),
    authenticated_guard=get_authenticated_guard_as_dependency("update users"),
):
    return users_service.update(id, update_user_dto)


@users_router.delete("/{id}", response_model=dict)
def delete(
    id: int,
    users_service: UsersService = Depends(get_users_service),
    authenticated_guard=get_authenticated_guard_as_dependency("delete users"),
):
    users_service.delete(id)
    return {"detail": "User deleted successfully"}
