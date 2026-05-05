from fastapi import FastAPI, status, Depends, HTTPException
import models
from database import engine, AsyncSessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
import auth

app = FastAPI()
app.include_router(auth.router)

async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)