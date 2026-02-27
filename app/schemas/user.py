from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr
from typing import List
from pydantic import BaseModel, ConfigDict
from app.models.role import Role
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None
    is_active: bool = True


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    # password: str
    is_active: bool = True
    role_ids: List[int] = []

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    is_active: Optional[bool] = None


class UserInDBBase(UserBase):
    id: int

    class Config:
        from_attributes = True

class RoleResponse(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)

class UserResponse(UserInDBBase):
    created_at: datetime
    updated_at: datetime
    roles: List[RoleResponse]


    model_config = ConfigDict(from_attributes=True)

