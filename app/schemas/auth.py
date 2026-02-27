from pydantic import BaseModel, EmailStr

class UserAuth(BaseModel):
    email: EmailStr
    password: str


class SignupRequest(BaseModel):
    email: str
    password: str
    is_active=bool
    full_name=str
