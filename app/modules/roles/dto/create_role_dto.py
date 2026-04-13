from sqlmodel import SQLModel


class CreateRoleDto(SQLModel):
    name: str
    permissions_ids: list[int]
