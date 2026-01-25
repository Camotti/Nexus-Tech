from fastapi import APIRouter
from .schemas import ProductBase, ProductOut
from .utils import clean_product_data

router = APIRouter(prefix="/products", tags=["Products"])

db_products = []

@router.get("/", response_model=list[ProductOut])
def get_products():
    return db_products

@router.post("/", response_model=ProductOut)
def create_product(product: ProductBase):
    # Aplicamos tu lógica de limpieza (ETL)
    name, cat= clean_product_data(product.name, product.category)

    new_prod= {
        "id": len(db_products) +1,
        **product.model_dump()
    }
    new_prod["name"], new_prod["category"]= name, cat
    db_products.append(new_prod)
    return new_prod
