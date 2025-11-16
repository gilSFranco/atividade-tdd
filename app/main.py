from fastapi import FastAPI, HTTPException

app = FastAPI(title="Aplicando TDD em Python - Atividade", version="1.0.0")

items = [{"id": 1, "nome": "shampoo", "esgotado": False}]


@app.get("/items/{id}")
def getItems(id: int):
    for item in items:
        if item["id"] == id:
            return item
    raise HTTPException(status_code=404, detail="Item não existe.")
