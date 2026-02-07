from typing import List
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from config import SP_SELECT_ALL, SP_INSERT, SP_UPDATE, SP_DELETE
from db import run_call_fetchall, run_call_commit
from schemas import ProductoIn, ProductoOut
from utils import map_row, buscar_por_id_local

app = FastAPI(title="Productos API (SPs MySQL)", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/productos", response_model=List[ProductoOut])
def listar_productos():
    rows = run_call_fetchall(f"{SP_SELECT_ALL}()")
    return [map_row(r) for r in rows]

@app.get("/productos/{producto_id}", response_model=ProductoOut)
def obtener_producto(producto_id: int):
    rows = run_call_fetchall(f"{SP_SELECT_ALL}()")
    p = buscar_por_id_local(rows, producto_id)
    if not p:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return p

@app.post("/productos", response_model=ProductoOut, status_code=201)
def crear_producto(payload: ProductoIn):
    res = run_call_commit(f"{SP_INSERT}(%s,%s,%s)", (payload.nombre, str(payload.precio), payload.categoria_id))
    if not res:
        raise HTTPException(status_code=500, detail="El SP de inserción no devolvió el id")
    first_row = res[0]
    if not isinstance(first_row, dict) or not first_row:
        raise HTTPException(status_code=500, detail="Respuesta inesperada del SP de inserción")
    new_id = list(first_row.values())[0]
    try:
        new_id = int(new_id)
    except Exception:
        raise HTTPException(status_code=500, detail="Id devuelto por el SP no es entero")

    rows = run_call_fetchall(f"{SP_SELECT_ALL}()")
    p = buscar_por_id_local(rows, new_id)
    if not p:
        return ProductoOut(id=new_id, nombre=payload.nombre, precio=payload.precio, categoria_id=payload.categoria_id)
    return p

@app.put("/productos/{producto_id}", response_model=ProductoOut)
def actualizar_producto(producto_id: int, payload: ProductoIn):
    _ = run_call_commit(f"{SP_UPDATE}(%s,%s,%s,%s)", (producto_id, payload.nombre, str(payload.precio), payload.categoria_id))
    rows = run_call_fetchall(f"{SP_SELECT_ALL}()")
    p = buscar_por_id_local(rows, producto_id)
    if not p:
        raise HTTPException(status_code=404, detail="Producto no encontrado tras actualizar")
    return p

@app.delete("/productos/{producto_id}", status_code=204)
def borrar_producto(producto_id: int):
    _ = run_call_commit(f"{SP_DELETE}(%s)", (producto_id,))
    return None

