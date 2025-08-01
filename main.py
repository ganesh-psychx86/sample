from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Pydantic model for request body
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

@app.post("/items/")
def create_item(item: Item):
    total_price = item.price + (item.tax if item.tax else 0)
    return {
        "item_name": item.name,
        "description": item.description,
        "total_price": total_price
    }
