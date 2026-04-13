from sqlmodel import SQLModel


class CreateUserDto(SQLModel):
    name: str
    email: str
    password: str
    role_id: int
