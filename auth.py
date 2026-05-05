from datetime import timedelta, datetime
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy import select
from starlette import status
from database import AsyncSessionLocal, get_db, AsyncSession
from models import User
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError
from schemas import CreateUserSchema, UserResponseSchema
import hashlib
from .security import create_access_token

router = APIRouter(
    prefix='/auth',
    tags=['auth']
)

SECRET_KEY = 'af7c0f6a7ca44aba2416fc662c182c8af05c7a70243b1bdae65d5c4877fa3d38'
ALGORITHM = 'HS256',

bcrypt_context = CryptContext(schemes=['argon2'], deprecated = 'auto')
oauth2_bearer = OAuth2PasswordBearer(tokenUrl='auth/token')


class TokenModel(BaseModel):
    access_token: str
    token_type: str

db_dependency = Annotated[AsyncSession, Depends(get_db)]

@router.post("/register", status_code=status.HTTP_201_CREATED)
async def register(db: db_dependency,
                      create_user_request: CreateUserSchema):
    create_user_model = User(
        username=create_user_request.username, 
        password=bcrypt_context.hash(create_user_request.password),
    )
    db.add(create_user_model)
    await db.commit()
    await db.refresh(create_user_model)
    
    return {"message": "User created", "user": UserResponseSchema}

@router.post("/login", status_code=status.HTTP_200_OK)
async def login(db: db_dependency, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    query = select(User).where(User.username == form_data.username)
    result = await db.execute(query)
    user = result.scalar_one_or_none()

    if not user or not bcrypt_context.verify(form_data.password, user.password):
        raise HTTPException(
            status_code=401,
            detail="Username yoki parol xato",
        )
    token_data = {"sub": user.username, "id": user.id}
    access_token = create_access_token(data=form_data)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": UserResponseSchema
    }