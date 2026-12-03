
from fastapi import FastAPI, HTTPException

from .db import conectar
from .schemas import Cultivo, CultivoNuevo
app = FastAPI(title="API de cultivos")
@app.get("/api/cultivos", response_model=list[Cultivo])
def listar_cultivos():
    with conectar() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT id, nombre_cultivo, area_cultivo,descripcion, cantidad_semillas FROM lotes ORDER BY id")
            return cursor.fetchall()
@app.post("/api/cultivos", response_model=Cultivo, status_code=201)
def crear_cultivo(datos: CultivoNuevo):
    nombre_cultivo = datos.nombre_cultivo.strip()
    if not nombre_cultivo:
        raise HTTPException(422, "Escribe un título válido")
    area_cultivo = datos.area_cultivo
    if not area_cultivo:
        raise HTTPException(422, "Escribe un área válida")
    descripcion = datos.descripcion.strip()
    if not descripcion:
        raise HTTPException(422, "Escribe una descripción válida")
    cantidad_semillas = datos.cantidad_semillas

    with conectar() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute("INSERT INTO lotes(nombre_cultivo, area_cultivo, descripcion, cantidad_semillas) VALUES (%s, %s, %s, %s)",(nombre_cultivo, area_cultivo, descripcion, cantidad_semillas)
            )

            id_nuevo = cursor.lastrowid
            conexion.commit()

            return Cultivo(
                id=id_nuevo,
                nombre_cultivo=nombre_cultivo,
                area_cultivo=area_cultivo,
                descripcion=descripcion,
                cantidad_semillas=cantidad_semillas
            )
@app.delete("/api/cultivos/{id}", status_code=204)
def eliminar_cultivo(id: int):

    with conectar() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute("DELETE FROM lotes WHERE id = %s", (id,))

            if cursor.rowcount == 0:
                raise HTTPException(404, "Cultivo no encontrado")

            conexion.commit()
