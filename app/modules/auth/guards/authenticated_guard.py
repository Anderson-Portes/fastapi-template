from app.utils.jwt_util import JWTUtil
from fastapi.security import OAuth2PasswordBearer
from fastapi import Request, HTTPException, Depends
from app.modules.users.users_repository import UsersRepository
from app.modules.users.users_repository import get_users_repository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login", auto_error=False)


class AuthenticatedGuard:

    def __init__(self, permission_required: str | None):
        self.permission_required = permission_required

    async def __call__(
        self,
        request: Request,
        token: str = Depends(oauth2_scheme),
        users_repository: UsersRepository = Depends(get_users_repository),
    ):
        if not token:
            raise HTTPException(status_code=401, detail="Token não fornecido")
        payload = JWTUtil.decode_token(token)
        if not payload or "error" in payload:
            raise HTTPException(
                status_code=401,
                detail=payload.get("error", "Token inválido ou expirado"),
            )
        user_id = payload.get("user_id")
        user = users_repository.find_by_id(user_id)
        if not user or (
            self.permission_required
            and not users_repository.check_user_permission_by_name(
                user_id, self.permission_required
            )
        ):
            raise HTTPException(
                status_code=401,
                detail="Unauthorized",
            )
        return user


def get_authenticated_guard_as_dependency(permission_required: str | None = None):
    return Depends(AuthenticatedGuard(permission_required))
