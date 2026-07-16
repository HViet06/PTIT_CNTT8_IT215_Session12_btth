# Viết hàm lấy dữ liệu database

# hàm lấy danh sách sản phẩm 
from model import Product
from fastapi import HTTPException
from sqlalchemy.orm import Session

def get_all_product(db):
    products = db.query(Product).all()
    return {
        "data": products
    }
# hàm lấy chi tiết sản phẩm 
def get_product_detail(product_id: int, db: Session):
    product = db.query(Product).filter(Product.id == product_id).first()
    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sản phẩm"
        )
    return {
        "message": "Tìm thấy thành công",
        "data": product
    }

# hàm xóa
def delete_product(product_id: int, db: Session):
    product = db.query(Product).filter(Product.id== product_id).first()
    if product is None:
        raise HTTPException(status_code=404, detail="Khong tim thay")
    db.delete(product)
    db.commit()
    return{
        "message": "xoa san pham thanh cong"
    }

# hàm cập nhật
def update_product(product_id: int, name: str, price: float, db: Session):
    product =db.query(Product).filter(Product.id == product.id)
    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Khong tim thay san pham"
        )
    product_name = update_product.name
    product_price = update_product.price
    db.commit()
