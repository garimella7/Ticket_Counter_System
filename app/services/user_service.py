from sqlalchemy.orm import Session

from app.repositories.user_repository import UserRepository
from app.repositories.role_repository import RoleRepository

from app.schemas.user import UserCreate, UserUpdate


class UserService:

    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)
        self.role_repository = RoleRepository(db)

    def create_user(self, user: UserCreate):

        existing = self.user_repository.get_by_username(user.username)

        if existing:
            raise ValueError("Username already exists.")

        role = self.role_repository.get_by_id(user.role_id)

        if not role:
            raise ValueError("Selected role does not exist.")

        return self.user_repository.create(user)

    def get_all_users(self):
        return self.user_repository.get_all()

    def get_user_by_id(self, user_id: int):

        user = self.user_repository.get_by_id(user_id)

        if not user:
            raise ValueError("User not found.")

        return user

    def update_user(self, user_id: int, user_data: UserUpdate):

        user = self.user_repository.get_by_id(user_id)

        if not user:
            raise ValueError("User not found.")

        existing = self.user_repository.get_by_username(
            user_data.username
        )

        if existing and existing.id != user_id:
            raise ValueError("Username already exists.")

        role = self.role_repository.get_by_id(user_data.role_id)

        if not role:
            raise ValueError("Selected role does not exist.")

        user.role_id = user_data.role_id
        user.username = user_data.username
        user.first_name = user_data.first_name
        user.last_name = user_data.last_name
        user.email = user_data.email
        user.phone_number = user_data.phone_number
        user.is_active = user_data.is_active

        self.user_repository.update()

        return user

    def deactivate_user(self, user_id: int):

        user = self.user_repository.get_by_id(user_id)

        if not user:
            raise ValueError("User not found.")

        if not user.is_active:
            raise ValueError("User is already inactive.")

        return self.user_repository.deactivate(user)