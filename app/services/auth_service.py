from sqlalchemy.orm import Session

from app.core.auth import create_access_token
from app.core.security import verify_password
from app.repositories.user_repository import UserRepository


class AuthService:

    def __init__(self, db: Session):
        self.user_repository = UserRepository(db)

    def login(self, username: str, password: str):

        user = self.user_repository.get_by_username(username)

        if not user:
            raise ValueError("Invalid username or password.")

        if not user.is_active:
            raise ValueError("User account is inactive.")

        if not verify_password(password, user.password_hash):
            raise ValueError("Invalid username or password.")

        token = create_access_token(
            {
                "sub": user.username
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }