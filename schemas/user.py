from pydantic import BaseModel, ConfigDict
from models.enums import RoleEnum

class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    role: RoleEnum = RoleEnum.VIEWER # Default to Viewer

class UserResponse(BaseModel):
    id: str
    username: str
    email: str
    role: RoleEnum
    is_active: bool

    # This tells Pydantic to read data even if it's not a dict, but an ORM model
    model_config = ConfigDict(from_attributes=True) 

class Token(BaseModel):
    access_token: str
    token_type: str