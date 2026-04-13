from sqlmodel import SQLModel


class CreatePermissionDto(SQLModel):
    name: str
