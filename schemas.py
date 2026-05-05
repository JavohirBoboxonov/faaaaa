from pydantic import BaseModel
from models import *

class CreateUserSchema(BaseModel):
    id: int
    username: str
    email: str
    password: str
    role: str = 'user'
    is_staff: bool = False
    is_active: bool = True

class UserResponseSchema(BaseModel):
    id: int
    username: str
    email: str
    role: str
    is_staff: bool
    is_active: bool
    
    class Config:
        from_attributes = True


class CreateProductScheme(BaseModel):
    id:int
    owner: str
    title: str
    count: int
    price: float
    desc: str

class ProductResponseSchema(BaseModel):
    id: int
    title: str
    count: int
    price: float
    desc: str
    owner_id: int
    
    class Config:
        from_attributes = True

class CreateCommentSchema(BaseModel):
    id:int
    user: str
    product: int
    text: str

class CommentResponseSchema(BaseModel):
    id: int
    text: str
    user_id: int
    product_id: int
    
    class Config:
        from_attributes = True