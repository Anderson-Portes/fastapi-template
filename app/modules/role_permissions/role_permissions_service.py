from fastapi import Depends
from .role_permissions_repository import (
    get_role_permissions_repository,
    RolePermissionsRepository,
)


class RolePermissionsService:
    def __init__(self, role_permissions_repository: RolePermissionsRepository):
        self.role_permissions_repository = role_permissions_repository

    def sync_by_role_id_and_permissions_ids(
        self, role_id: int, permission_ids: list[int]
    ):
        return self.role_permissions_repository.sync_by_role_id_and_permissions_ids(
            role_id, permission_ids
        )


def get_role_permissions_service(
    repository=Depends(get_role_permissions_repository),
) -> RolePermissionsService:
    return RolePermissionsService(repository)
