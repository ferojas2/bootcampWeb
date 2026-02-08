from fastapi import FastAPI, HTTPException
import json
app = FastAPI()

def leer_datos():
    with open("libros.json","r", encoding="utf-8") as f:
        return json.load(f)
    
@app.get("/libros/{libro_id}")
def buscar_libro(libro_id: int):
    datos = leer_datos()
    for libro in datos:
        if libro["id"] == libro_id:
            return libro
        raise HTTPException(status_code=404, detail="El libro nonexiste")