from fastapi import FastAPI 
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

app = FastAPI()
product_id = 1

def genarate_id():
    global product_id
    product_id += 1


class CreateProduct(BaseModel):
    name: str
    category: str
    quantity: int
    price: float


class Products(CreateProduct):
    id: int
    added_at: datetime


class ProductDatabase:
    def __init__(self):
        self.items: List[Products] = []
    
    def add_product(self, item: Products):
        self.items.append(item)
    
    def all_products(self):
        return self.items


instance_product = ProductDatabase()


class ProductsUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    quantity: Optional[int] = None
    price: Optional[float] = None


@app.get("/")
def home():
    return {"message": "Welcome!"}


@app.post("/products")
def add_products(product: CreateProduct):
    for existing_product in instance_product.items:
        if existing_product.name == product.name:
            return {
                "success": False,
                "message": "Product already exists"
            }

    global product_id
    new_product = Products(
        name=product.name,
        category=product.category,
        quantity=product.quantity,
        price=product.price,
        id=product_id,
        added_at=datetime.utcnow()
    )
    genarate_id()
    instance_product.add_product(new_product)
    return {
        "success": True,
        "data": new_product,
        "message": "Product added successfully"
    }


@app.get("/products")
def get_all_products():
    return {
        "success": True,
        "data": instance_product.all_products()
    }


@app.get("/product/{id}")
def get_product_id(id: int):
    for existing_product in instance_product.items:
        if existing_product.id == id:
            return {
                "success": True,
                "data": existing_product
            }
    return {
        "success": False,
        "message": "Product does not exist"
    }


@app.put("/products/{id}")
def update_product(id: int, product: ProductsUpdate):
    for existing_product in instance_product.items:
        if existing_product.id == id:
            if product.name:
                existing_product.name = product.name
            if product.quantity:
                existing_product.quantity = product.quantity
            if product.category:
                existing_product.category = product.category
            if product.price:
                existing_product.price = product.price
            return {
                "success": True,
                "data": existing_product,
                "message": "Product updated successfully"
            }
    return {
        "success": False,
        "message": "Product does not exist"
    }


@app.delete("/product/{id}")
def delete_product(id: int):
    for existing_product in instance_product.items:
        if existing_product.id == id:
            instance_product.items.remove(existing_product)
            return {
                "success": True,
                "message": f"Product with id {id} deleted successfully"
            }
    return {
        "success": False,
        "message": f"No product with id {id} exists"
    }
