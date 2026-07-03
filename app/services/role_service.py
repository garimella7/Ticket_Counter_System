from sqlalchemy.orm import Session

from app.repositories.role_repository import RoleRepository
from app.schemas.role import RoleCreate, RoleUpdate


class RoleService:

    def __init__(self, db: Session):
        self.repository = RoleRepository(db)

    def create_role(self, role: RoleCreate):

        existing = self.repository.get_by_name(role.RoleName)

        if existing:
            raise ValueError("Role already exists.")

        return self.repository.create(role)

    def get_all_roles(self):
        return self.repository.get_all()

    def get_role_by_id(self, role_id: int):

        role = self.repository.get_by_id(role_id)

        if not role:
            raise ValueError("Role not found.")

        return role

    def update_role(self, role_id: int, role_data: RoleUpdate):

        role = self.repository.get_by_id(role_id)

        if not role:
            raise ValueError("Role not found.")

        existing = self.repository.get_by_name(role_data.RoleName)

        if existing and existing.RoleId != role_id:
            raise ValueError("Role name already exists.")

        role.RoleName = role_data.RoleName
        role.Description = role_data.Description

        self.repository.update()

        return role

    def deactivate_role(self, role_id: int):

        role = self.repository.get_by_id(role_id)

        if not role:
            raise ValueError("Role not found.")

        if not role.IsActive:
            raise ValueError("Role is already inactive.")

        return self.repository.deactivate(role)