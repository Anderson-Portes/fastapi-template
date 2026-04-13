from app.utils.hash_util import HashUtil
from fastapi import Depends, HTTPException
from app.modules.users.users_model import User
from app.modules.users.users_repository import UsersRepository
from app.modules.users.dto.update_user_dto import UpdateUserDto
from app.modules.users.dto.create_user_dto import CreateUserDto
from app.modules.users.users_repository import get_users_repository


class UsersService:
    def __init__(self, users_repository: UsersRepository):
        self.users_repository = users_repository

    def find_all(self):
        return self.users_repository.find_all()

    def find_by_id(self, id: int):
        user = self.users_repository.find_by_id(id)
        if not user:
            raise HTTPException(code=404, detail="User not found.")
        return user

    def create(self, create_user_dto: CreateUserDto):
        email_exists = self.users_repository.find_by_email(create_user_dto.email)
        if email_exists:
            raise HTTPException(code=400, detail="Email already in use.")
        password_hash = HashUtil.hash(create_user_dto.password)
        user = User(
            name=create_user_dto.name,
            email=create_user_dto.email,
            password=password_hash,
            role_id=create_user_dto.role_id,
        )
        return self.users_repository.create(user)

    def update(self, id: int, update_user_dto: UpdateUserDto):
        email_exists = self.users_repository.find_by_email(update_user_dto.email)
        if email_exists and email_exists.id != id:
            raise HTTPException(code=400, detail="Email already in use.")
        user = User(
            name=update_user_dto.name,
            email=update_user_dto.email,
            role_id=update_user_dto.role_id,
        )
        if update_user_dto.password:
            password_hash = HashUtil.hash(update_user_dto.password)
            user.password = password_hash
        return self.users_repository.update(id, user)

    def delete(self, id: int):
        return self.users_repository.delete(id)


def get_users_service(
    users_repository: UsersRepository = Depends(get_users_repository),
) -> UsersService:
    return UsersService(users_repository)
