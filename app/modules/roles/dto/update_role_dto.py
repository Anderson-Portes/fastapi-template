from sqlmodel import SQLModel


class UpdateRoleDto(SQLModel):
    name: str
    permissions_ids: list[int]
