from fastapi import Depends
from fastapi import HTTPException
from app.utils.jwt_util import JWTUtil
from app.utils.hash_util import HashUtil
from app.modules.users.users_model import User
from app.modules.roles import roles_repository
from app.modules.auth.dto.login_dto import LoginDto
from app.modules.auth.dto.register_dto import RegisterDto
from app.modules.roles.roles_repository import RolesRepository
from app.modules.roles.roles_repository import get_roles_repository
from app.modules.users.users_repository import UsersRepository, get_users_repository


class AuthService:
    def __init__(
        self, users_repository: UsersRepository, roles_repository: RolesRepository
    ):
        self.users_repository = users_repository
        self.roles_repository = roles_repository

    def register(self, register_dto: RegisterDto):
        password_hash = HashUtil.hash(register_dto.password)
        role = self.roles_repository.find_by_name("USER")
        role_id = role.id if role else None
        user = User(
            name=register_dto.name,
            email=register_dto.email,
            password=password_hash,
            role_id=role_id,
        )
        return self.users_repository.create(user)

    def login(self, login_dto: LoginDto):
        user = self.users_repository.find_by_email(login_dto.email)
        if not user or not HashUtil.verify(login_dto.password, user.password):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        token = JWTUtil.create_access_token({"user_id": user.id})
        return {"access_token": token}


def get_auth_service(
    users_repository: UsersRepository = Depends(get_users_repository),
    roles_repository: RolesRepository = Depends(get_roles_repository),
) -> AuthService:
    return AuthService(users_repository, roles_repository)
