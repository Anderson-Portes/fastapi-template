from fastapi import Depends, HTTPException
from app.modules.roles.roles_model import Role
from app.modules.roles.dto.create_role_dto import CreateRoleDto
from app.modules.roles.dto.update_role_dto import UpdateRoleDto
from app.modules.roles.roles_repository import RolesRepository, get_roles_repository


class RolesService:
    def __init__(
        self,
        roles_repository: RolesRepository,
    ):
        self.roles_repository = roles_repository

    def find_all(self):
        return self.roles_repository.find_all()

    def find_by_id(self, id: int):
        role = self.roles_repository.find_by_id(id)
        if not role:
            raise HTTPException(code=404, detail="Role not found")
        return role

    def create(self, create_role_dto: CreateRoleDto):
        role = Role(name=create_role_dto.name)
        self.roles_repository.create(role)
        return role

    def update(self, id: int, update_role_dto: UpdateRoleDto):
        role = Role(name=update_role_dto.name)
        self.role_permissions_repository.sync_by_role_id_and_permissions_ids(
            id, update_role_dto.permissions_ids
        )
        return self.roles_repository.update(id, role)

    def delete(self, id: int):
        return self.roles_repository.delete(id)


def get_roles_service(
    repository=Depends(get_roles_repository),
) -> RolesService:
    return RolesService(repository)
