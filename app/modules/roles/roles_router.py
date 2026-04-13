from typing import List
from .roles_model import Role
from fastapi import APIRouter, Depends
from .dto.create_role_dto import CreateRoleDto
from .dto.update_role_dto import UpdateRoleDto
from .roles_service import RolesService, get_roles_service
from app.modules.auth.guards.authenticated_guard import (
    get_authenticated_guard_as_dependency,
)
from app.modules.role_permissions.role_permissions_service import (
    get_role_permissions_service,
    RolePermissionsService,
)


roles_router = APIRouter(prefix="/api/roles", tags=["Roles"])


@roles_router.get("/", response_model=List[Role])
def find_all(
    roles_service: RolesService = Depends(get_roles_service),
    authenticated_guard=get_authenticated_guard_as_dependency("list roles"),
):
    return roles_service.find_all()


@roles_router.get("/{id}", response_model=Role)
def find_by_id(
    id: int,
    roles_service: RolesService = Depends(get_roles_service),
    authenticated_guard=get_authenticated_guard_as_dependency("find roles"),
):
    return roles_service.find_by_id(id)


@roles_router.post("/", response_model=Role)
def create(
    create_role_dto: CreateRoleDto,
    roles_service: RolesService = Depends(get_roles_service),
    role_permissions_service: RolePermissionsService = Depends(
        get_role_permissions_service
    ),
    authenticated_guard=get_authenticated_guard_as_dependency("create roles"),
):
    role = roles_service.create(create_role_dto)
    role_permissions_service.sync_by_role_id_and_permissions_ids(
        role.id, create_role_dto.permissions_ids
    )
    return role


@roles_router.put("/{id}", response_model=Role)
def update(
    id: int,
    update_role_dto: UpdateRoleDto,
    roles_service: RolesService = Depends(get_roles_service),
    role_permissions_service: RolePermissionsService = Depends(
        get_role_permissions_service
    ),
    authenticated_guard=get_authenticated_guard_as_dependency("update roles"),
):
    role = roles_service.update(id, update_role_dto)
    role_permissions_service.sync_by_role_id_and_permissions_ids(
        role.id, update_role_dto.permissions_ids
    )
    return role


@roles_router.delete("/{id}", response_model=dict)
def delete(
    id: int,
    roles_service: RolesService = Depends(get_roles_service),
    authenticated_guard=get_authenticated_guard_as_dependency("delete roles"),
):
    roles_service.delete(id)
    return {"detail": "Role deleted successfully"}
