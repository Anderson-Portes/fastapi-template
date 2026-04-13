from .permissions_model import Permission
from fastapi import Depends, HTTPException
from app.modules.permissions.dto.update_permission_dto import UpdatePermissionDto
from app.modules.permissions.dto.create_permission_dto import CreatePermissionDto
from .permissions_repository import get_permissions_repository, PermissionsRepository


class PermissionsService:
    def __init__(self, permissions_repository: PermissionsRepository):
        self.permissions_repository = permissions_repository

    def find_all(self):
        return self.permissions_repository.find_all()

    def find_by_id(self, id: int):
        permission = self.permissions_repository.find_by_id(id)
        if not permission:
            raise HTTPException(code=404, detail="Permission not found.")
        return permission

    def create(self, create_permission_dto: CreatePermissionDto):
        permission = Permission(name=create_permission_dto.name)
        return self.permissions_repository.create(permission)

    def update(self, id: int, update_permission_dto: UpdatePermissionDto):
        permission = Permission(name=update_permission_dto.name)
        return self.permissions_repository.update(id, permission)

    def delete(self, id: int):
        return self.permissions_repository.delete(id)


def get_permissions_service(
    repository=Depends(get_permissions_repository),
) -> PermissionsService:
    return PermissionsService(repository)
