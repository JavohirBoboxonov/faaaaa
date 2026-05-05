from .models import Product, Comment
from .schemas import (
    ProductResponseSchema, 
    CommentResponseSchema,
    CreateProductSchema,
)
from fastapi import APIRouter, Depends
from database import get_db, AsyncSession

router = APIRouter()

@router.post("/productcreate", response_model=list[ProductResponseSchema])
async def create_product(product: CreateProductSchema, db: AsyncSession = Depends(get_db)):
    db_product = db.query()