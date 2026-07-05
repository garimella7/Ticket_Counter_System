from sqlalchemy.orm import Session
from app.core.security import hash_password

from app.models.user import User
from app.schemas.user import UserCreate


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, user: UserCreate) -> User:

        db_user = User(
            role_id=user.role_id,
            username=user.username,
            password_hash=hash_password(user.password),
            first_name=user.first_name,
            last_name=user.last_name,
            email=user.email,
            phone_number=user.phone_number
        )

        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)

        return db_user

    def get_by_username(self, username: str):

        return (
            self.db.query(User)
            .filter(User.username == username)
            .first()
        )

    def get_all(self):

        return (
            self.db.query(User)
            .filter(User.is_active == True)
            .order_by(User.username)
            .all()
        )

    def get_by_id(self, user_id: int):

        return (
            self.db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    def update(self):

        self.db.commit()

    def deactivate(self, user: User):

        user.is_active = False

        self.db.commit()
        self.db.refresh(user)

        return user