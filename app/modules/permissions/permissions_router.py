from typing import List
from fastapi import APIRouter, Depends
from .permissions_model import Permission
from .permissions_service import get_permissions_service, PermissionsService
from app.modules.permissions.dto.create_permission_dto import CreatePermissionDto
from app.modules.permissions.dto.update_permission_dto import UpdatePermissionDto
from app.modules.auth.guards.authenticated_guard import (
    get_authenticated_guard_as_dependency,
)

permissions_router = APIRouter(
    prefix="/api/permissions",
    tags=["Permissions"],
)


@permissions_router.get("/", response_model=List[Permission])
def find_all(
    permissions_service: PermissionsService = Depends(get_permissions_service),
    authenticated_guard=get_authenticated_guard_as_dependency("list permissions"),
):
    return permissions_service.find_all()


@permissions_router.get("/{id}", response_model=Permission)
def find_by_id(
    id: int,
    permissions_service: PermissionsService = Depends(get_permissions_service),
    authenticated_guard=get_authenticated_guard_as_dependency("find permissions"),
):
    return permissions_service.find_by_id(id)


@permissions_router.post("/", response_model=Permission)
def create(
    create_permission_dto: CreatePermissionDto,
    permissions_service: PermissionsService = Depends(get_permissions_service),
    authenticated_guard=get_authenticated_guard_as_dependency("create permissions"),
):
    return permissions_service.create(create_permission_dto)


@permissions_router.put("/{id}", response_model=Permission)
def update(
    id: int,
    update_permission_dto: UpdatePermissionDto,
    permissions_service: PermissionsService = Depends(get_permissions_service),
    authenticated_guard=get_authenticated_guard_as_dependency("update permissions"),
):
    return permissions_service.update(id, update_permission_dto)


@permissions_router.delete("/{id}", response_model=dict)
def delete(
    id: int,
    permissions_service: PermissionsService = Depends(get_permissions_service),
    authenticated_guard=get_authenticated_guard_as_dependency("delete permissions"),
):
    permissions_service.delete(id)
    return {"detail": "Permission deleted successfully"}
