from sqlmodel import SQLModel


class LoginDto(SQLModel):
    email: str
    password: str
