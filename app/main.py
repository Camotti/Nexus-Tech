from fastapi import FastAPI
from app.products.router import router as products_router
# Este archivo enciende la api
app = FastAPI(title="Nexus Tech Api")

# ESTA LÍNEA ES LA QUE ACTIVA EL SWAGGER PARA PRODUCTOS
app.include_router(products_router)

@app.get("/")
def root():
    return {"message": "Welcome to Nexus Tech API"}
