import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from typing import List

class User(BaseModel):
    id: int
    name: str
    email: str

class Item(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

app = FastAPI()

items = [
    {"id": 1, "title": "Foo", "description": "The Foo widget", "price": 45.2, "tax": 3.2},
    {"id": 2, "title": "Bar", "description": "The Bar widget", "price": 10.99},
    {"id": 3, "title": "Baz", "description": "This is a long description of the Baz widget", "price": 7.95},
    {"id": 4, "title": "Ux", "description": "An item", "price": 1.99},
    {"id": 5, "title": "Uy", "price": 5.99}
]

@app.get("/items/")
def read_items():
    return items

@app.get("/items/{item_id}")
def read_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item
    return {"error": "item not found"}

@app.post("/items/")
def create_item(item: Item):
    items.append(item.dict())
    return item

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    for i in items:
        if i["id"] == item_id:
            i.update(item.dict(exclude_unset=True))
            return i
    return {"error": "item not found"}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for i in items:
        if i["id"] == item_id:
            items.remove(i)
            return {"message": "item deleted"}
    return {"error": "item not found"}

@app.get("/users/")
def read_users():
    return [
        {"id": 1, "name": "John Doe", "email": "johndoe@example.com"},
        {"id": 2, "name": "Jane Doe", "email": "janedoe@example.com"}
    ]

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)