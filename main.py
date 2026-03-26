from fastapi import FastAPI
from typing import Optional

app = FastAPI()


@app.get("/hello")
def read_hello():
    return {"message": "Hello, FastAPI!"}


@app.get("/square/{number}")
def get_square(number: int):
    return {"number": number, "square": number * number}


@app.get("/greet")
def greet_user(name: str, age: Optional[int] = None):
    return {"message": f"Hello, {name}!", "age": age}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Optional[str] = None):
    return {"item_id": item_id, "q": q}


@app.get("/calc")
def calculate(a: int, b: int):
    result = {
        "a": a,
        "b": b,
        "sum": a + b,
        "diff": a - b,
        "prod": a * b
    }

    if b == 0:
        result["div"] = "undefined"
    else:
        result["div"] = a / b

    return result