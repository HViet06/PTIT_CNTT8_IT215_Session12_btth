"""
Viết API 
1. Test API
"""
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import get_db
from model import Product
from service import get_all_product
from service import get_product_detail
from service import delete_product
app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "api dang chay"
    }

# api lấy danh sách sản phẩm 
@app.get("/products")
def get_products(db:Session= Depends(get_db)):
    return get_all_product(db)

# api lấy chi tiết sản phẩm
@app.get("/product/{product_id}")
def get_product(product_id: int, db:Session=Depends(get_db)):
    return get_product_detail(product_id, db)

@app.delete("/product/{product_id}")
def remove_product(product_id: int, db: Session=Depends(get_db)):
    return delete_product(product_id, db)