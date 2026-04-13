from app.modules.users.users_model import User
from fastapi import APIRouter, Depends
from app.modules.auth.dto.login_dto import LoginDto
from app.modules.auth.dto.register_dto import RegisterDto
from app.modules.auth.auth_service import AuthService, get_auth_service
from .guards.authenticated_guard import get_authenticated_guard_as_dependency

auth_router = APIRouter(prefix="/api/auth", tags=["Auth"])


@auth_router.post("/login")
def login(login_dto: LoginDto, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.login(login_dto)


@auth_router.post("/register", response_model=User)
def register(
    register_dto: RegisterDto,
    auth_service: AuthService = Depends(get_auth_service),
):
    return auth_service.register(register_dto)


@auth_router.get("/profile", response_model=User)
def profile(user_authenticated: User = get_authenticated_guard_as_dependency()):
    return user_authenticated
