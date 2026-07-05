from datetime import datetime

from jose import jwt

from app.core.config import (
    settings,
    ACCESS_TOKEN_EXPIRE_DELTA
)


def create_access_token(data: dict) -> str:
    """
    Generate a JWT access token.
    """

    payload = data.copy()

    expire = datetime.utcnow() + ACCESS_TOKEN_EXPIRE_DELTA

    payload.update(
        {
            "exp": expire
        }
    )

    return jwt.encode(
    payload,
    settings.SECRET_KEY,
    algorithm=settings.ALGORITHM
)