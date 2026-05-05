from sqlalchemy import (
    Column, 
    Integer, 
    String, 
    Boolean, 
    ForeignKey, 
    Numeric, 
    Text
)
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String(200), nullable=False)
    role = Column(String, default="user")
    is_staff = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    
    products = relationship('Product', back_populates='owner')
    comments = relationship('Comment', back_populates='user')

 
class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True)
    
    owner_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    
    title = Column(String(50), unique=True, index=True)
    count = Column(Integer, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    desc = Column(Text)
    
    owner = relationship('User', back_populates='products') 
    comments = relationship('Comment', back_populates='product')

class Comment(Base):
    __tablename__ = "comments"
    id = Column(Integer, primary_key=True, unique=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    text = Column(Text, nullable=False)

    user = relationship('User', back_populates='comments')
    product = relationship('Product', back_populates='comments')