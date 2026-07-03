from pydantic import BaseModel, ConfigDict, EmailStr


class UserBase(BaseModel):
    role_id: int
    username: str
    first_name: str
    last_name: str | None = None
    email: EmailStr | None = None
    phone_number: str | None = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    role_id: int
    username: str
    first_name: str
    last_name: str | None = None
    email: EmailStr | None = None
    phone_number: str | None = None
    is_active: bool


class UserResponse(UserBase):
    id: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)