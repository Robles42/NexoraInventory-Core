from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, database

app = FastAPI(title="Nexora Inventory API")

# Crear las tablas automáticamente al iniciar
models.Base.metadata.create_all(bind=database.engine)

@app.get("/")
def read_root():
    return {"message": "Bienvenido al Core de Inventarios Nexora"}

@app.post("/products/")
def create_product(name: str, brand: str, stock: int, price: float, db: Session = Depends(database.get_db)):
    db_product = models.Product(name=name, brand=brand, stock=stock, price=price)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@app.get("/products/")
def list_products(db: Session = Depends(database.get_db)):
    return db.query(models.Product).all()