from sqlmodel import SQLModel


class RegisterDto(SQLModel):
    name: str
    email: str
    password: str
