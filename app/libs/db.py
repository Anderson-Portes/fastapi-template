from app.settings.app_settings import settings
from app.modules.roles.roles_model import Role
from app.modules.users.users_model import User
from sqlmodel import create_engine, SQLModel, Session
from app.modules.permissions.permissions_model import Permission
from app.modules.role_permissions.role_permissions_model import RolePermission

DB_URL = f"postgresql+psycopg://{settings.DB_USER}:{settings.DB_PASSWORD}@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}"

engine = create_engine(DB_URL)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session() -> Session:
    with Session(engine, expire_on_commit=False) as session:
        yield session
