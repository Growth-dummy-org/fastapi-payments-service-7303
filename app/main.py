from fastapi import FastAPI

from . import store
from .models import Payments

# build variant 2
app = FastAPI(title="Payments service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/paymentss")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/paymentss")
def create(item: Payments):
    store.add(item.name)
    return item
