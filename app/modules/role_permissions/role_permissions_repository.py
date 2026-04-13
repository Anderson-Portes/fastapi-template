from fastapi import Depends
from sqlmodel import Session
from app.libs.db import get_session
from app.modules.role_permissions.role_permissions_model import RolePermission


class RolePermissionsRepository:
    def __init__(self, db: Session):
        self.db = db

    def sync_by_role_id_and_permissions_ids(
        self, role_id: int, permission_ids: list[int]
    ) -> list[RolePermission]:
        self.db.query(RolePermission).filter(RolePermission.role_id == role_id).delete()
        results = []
        for permission_id in permission_ids:
            results.append(RolePermission(role_id=role_id, permission_id=permission_id))
        self.db.add_all(results)
        self.db.commit()
        return results


def get_role_permissions_repository(
    db: Session = Depends(get_session),
) -> RolePermissionsRepository:
    return RolePermissionsRepository(db)
