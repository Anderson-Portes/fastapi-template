from app.modules.auth.auth_router import auth_router
from fastapi import FastAPI
from app.libs.db import create_db_and_tables
from app.modules.users.users_router import users_router
from app.modules.roles.roles_router import roles_router
from app.modules.permissions.permissions_router import permissions_router

app = FastAPI(on_startup=[create_db_and_tables], title="FastAPI Template")
app.include_router(users_router)
app.include_router(roles_router)
app.include_router(permissions_router)
app.include_router(auth_router)
