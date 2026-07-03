from datetime import datetime
from pydantic import BaseModel, ConfigDict


class RoleCreate(BaseModel):
    RoleName: str
    Description: str | None = None


class RoleUpdate(BaseModel):
    RoleName: str
    Description: str | None = None


class RoleResponse(BaseModel):
    RoleId: int
    RoleName: str
    Description: str | None = None
    IsActive: bool
    CreatedAt: datetime
    UpdatedAt: datetime

    model_config = ConfigDict(from_attributes=True)