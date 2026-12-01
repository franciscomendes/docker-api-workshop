import os

# Base de datos aislada para los tests (debe fijarse antes de importar la app)
os.environ["DATABASE_URL"] = "sqlite:///./test_tareas.db"

import pytest
from fastapi.testclient import TestClient

from app.database import Base, engine
from app.main import app


@pytest.fixture()
def client():
    Base.metadata.drop_all(bind=engine)
    with TestClient(app) as c:
        yield c


def test_raiz(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "mensaje" in r.json()


def test_salud(client):
    assert client.get("/salud").json() == {"estado": "ok"}


def test_crud_completo(client):
    r = client.post("/tareas", json={"titulo": "Aprender Docker"})
    assert r.status_code == 201
    tarea = r.json()
    assert tarea["completada"] is False

    assert client.get("/tareas").json() == [tarea]

    r = client.patch(f"/tareas/{tarea['id']}", json={"completada": True})
    assert r.status_code == 200
    assert r.json()["completada"] is True
    assert r.json()["titulo"] == "Aprender Docker"

    assert client.delete(f"/tareas/{tarea['id']}").status_code == 204
    assert client.get(f"/tareas/{tarea['id']}").status_code == 404


def test_validacion(client):
    assert client.post("/tareas", json={"titulo": ""}).status_code == 422
    assert client.post("/tareas", json={}).status_code == 422


def test_no_existe(client):
    assert client.get("/tareas/999").status_code == 404
