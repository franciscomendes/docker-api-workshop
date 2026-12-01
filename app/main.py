import os
import time
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Response, status
from sqlalchemy import select, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session

from . import models, schemas
from .database import Base, engine, get_db


def crear_tablas(reintentos: int = 10, espera: float = 1.0) -> None:
    """Crea las tablas. Reintenta por si la base de datos aún está arrancando
    (muy habitual cuando se levantan varios contenedores a la vez)."""
    for intento in range(1, reintentos + 1):
        try:
            Base.metadata.create_all(bind=engine)
            return
        except OperationalError:
            if intento == reintentos:
                raise
            print(f"Base de datos no lista (intento {intento}/{reintentos}), reintentando...")
            time.sleep(espera)


@asynccontextmanager
async def lifespan(app: FastAPI):
    crear_tablas()
    yield


app = FastAPI(
    title="API de Tareas",
    description="API de ejemplo para el workshop de Docker y APIs",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/", tags=["info"])
def raiz():
    # ENTORNO nos servirá para ver cómo se pasan variables de entorno a un contenedor
    return {"mensaje": "¡Hola desde la API de Tareas!", "entorno": os.getenv("ENTORNO", "local")}


@app.get("/salud", tags=["info"])
def salud(db: Session = Depends(get_db)):
    """Comprueba que la API y la base de datos responden."""
    db.execute(text("SELECT 1"))
    return {"estado": "ok"}


@app.get("/tareas", response_model=list[schemas.TareaSalida], tags=["tareas"])
def listar_tareas(db: Session = Depends(get_db)):
    return db.scalars(select(models.Tarea).order_by(models.Tarea.id)).all()


@app.post(
    "/tareas",
    response_model=schemas.TareaSalida,
    status_code=status.HTTP_201_CREATED,
    tags=["tareas"],
)
def crear_tarea(datos: schemas.TareaCrear, db: Session = Depends(get_db)):
    tarea = models.Tarea(titulo=datos.titulo)
    db.add(tarea)
    db.commit()
    db.refresh(tarea)
    return tarea


def _obtener_o_404(tarea_id: int, db: Session) -> models.Tarea:
    tarea = db.get(models.Tarea, tarea_id)
    if tarea is None:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")
    return tarea


@app.get("/tareas/{tarea_id}", response_model=schemas.TareaSalida, tags=["tareas"])
def obtener_tarea(tarea_id: int, db: Session = Depends(get_db)):
    return _obtener_o_404(tarea_id, db)


@app.patch("/tareas/{tarea_id}", response_model=schemas.TareaSalida, tags=["tareas"])
def actualizar_tarea(tarea_id: int, datos: schemas.TareaActualizar, db: Session = Depends(get_db)):
    tarea = _obtener_o_404(tarea_id, db)
    for campo, valor in datos.model_dump(exclude_unset=True).items():
        setattr(tarea, campo, valor)
    db.commit()
    db.refresh(tarea)
    return tarea


@app.delete("/tareas/{tarea_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["tareas"])
def borrar_tarea(tarea_id: int, db: Session = Depends(get_db)):
    tarea = _obtener_o_404(tarea_id, db)
    db.delete(tarea)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
