from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from . import db, schemas, crud

app = FastAPI(title="Ecommerce API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    db.init_db()

@app.get("/api/products", response_model=list[schemas.Product])
def list_products():
    return crud.get_products()

@app.post("/api/products", response_model=schemas.Product)
def create_product(p: schemas.ProductCreate):
    return crud.create_product(p)