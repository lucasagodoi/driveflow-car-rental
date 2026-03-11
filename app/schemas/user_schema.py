from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    cpf: str
    password: str


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    cpf: str
    is_admin: bool

    class Config:
        from_attributes = True