from app.settings.app_settings import settings
import jwt
from datetime import datetime, timedelta, timezone


class JWTUtil:

    @classmethod
    def create_access_token(self, data: dict) -> str:
        payload = data.copy()
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )
        payload.update({"exp": expire})
        encoded_jwt = jwt.encode(
            payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
        )
        return encoded_jwt

    @classmethod
    def decode_token(self, token: str) -> dict:
        try:
            decoded = jwt.decode(token, self.SECRET_KEY, algorithms=[self.ALGORITHM])
            return decoded
        except jwt.ExpiredSignatureError:
            return {"error": "Token expirado"}
        except jwt.InvalidTokenError:
            return {"error": "Token inválido"}
