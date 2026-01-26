from fastapi import APIRouter, HTTPException, Depends
from .schemas import ProductBase, ProductOut
from .utils import clean_product_data
from app.auth.utils import oauth2_scheme # Importación limpia desde la zona neutral

router = APIRouter(prefix="/products", tags=["Products"])
db_products = [] 

@router.get("/", response_model=list[ProductOut])
def get_products():
    return db_products

@router.post("/", response_model=ProductOut)
def create_product(product: ProductBase, token: str = Depends(oauth2_scheme)):
    name, cat = clean_product_data(product.name, product.category)
    new_prod = {"id": len(db_products) + 1, **product.model_dump()}
    new_prod["name"], new_prod["category"] = name, cat
    db_products.append(new_prod)
    return new_prod

@router.put("/{product_id}", response_model=ProductOut)
def upgrade_product(product_id: int, updated_data: ProductBase, token: str = Depends(oauth2_scheme)):
    for index, prod in enumerate(db_products):
        if prod["id"] == product_id:
            name, cat = clean_product_data(updated_data.name, updated_data.category)
            new_item = {"id": product_id, **updated_data.model_dump()}
            new_item["name"], new_item["category"] = name, cat
            db_products[index] = new_item
            return new_item
    raise HTTPException(status_code=404, detail="Product not found")

@router.delete("/{product_id}")
def delete_product(product_id: int, token: str = Depends(oauth2_scheme)):
    for index, prod in enumerate(db_products):
        if prod["id"] == product_id:
            db_products.pop(index)
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")