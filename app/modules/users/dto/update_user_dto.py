from sqlmodel import SQLModel


class UpdateUserDto(SQLModel):
    name: str
    email: str
    password: str | None
    role_id: int
