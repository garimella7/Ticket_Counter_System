from sqlalchemy.orm import Session

from app.models.role import Role
from app.schemas.role import RoleCreate, RoleUpdate


class RoleRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, role: RoleCreate) -> Role:

        db_role = Role(
            RoleName=role.RoleName,
            Description=role.Description
        )

        self.db.add(db_role)
        self.db.commit()
        self.db.refresh(db_role)

        return db_role

    def get_by_name(self, role_name: str):

        return (
            self.db.query(Role)
            .filter(Role.RoleName == role_name)
            .first()
        )

    def get_all(self):

        return (
            self.db.query(Role)
            .filter(Role.IsActive == True)
            .order_by(Role.RoleName)
            .all()
        )

    def get_by_id(self, role_id: int):

        return (
            self.db.query(Role)
            .filter(Role.RoleId == role_id)
            .first()
        )

    def update(self):

        self.db.commit()

    def deactivate(self, role: Role):

        role.IsActive = False

        self.db.commit()
        self.db.refresh(role)

        return role