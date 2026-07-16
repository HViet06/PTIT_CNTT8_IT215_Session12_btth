# Tạo các bảng giống như các bảng giống sql
from sqlalchemy import Column, INTEGER, String, Float
from sqlalchemy.orm import declarative_base
Base = declarative_base()
class Product(Base):
    __tablename__ = "products"
    id = Column(INTEGER, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)


