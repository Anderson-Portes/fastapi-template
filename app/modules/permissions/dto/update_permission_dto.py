from sqlmodel import SQLModel


class UpdatePermissionDto(SQLModel):
    name: str
