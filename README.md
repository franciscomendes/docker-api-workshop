# Workshop: Docker y APIs (2 h · nivel principiante)

Aprenderás a construir una API REST con **FastAPI**, empaquetarla con **Docker** y orquestarla junto a **PostgreSQL** con **Docker Compose**.

## Requisitos previos

- Docker Desktop (o Docker Engine + Compose v2) — comprueba con `docker --version` y `docker compose version`
- Python 3.10+ (solo para el ejercicio 1)
- Un editor de código y una terminal
- Recomendado: descargar antes las imágenes (`docker pull python:3.12-slim postgres:16-alpine`) por si la red del lugar va lenta

## Estructura

```
app/            API de ejemplo (FastAPI + SQLAlchemy)
tests/          Tests de la API (pytest)
exercises/      Enunciados de los ejercicios
solutions/      Dockerfile, .dockerignore y docker-compose.yml resueltos
```

El `Dockerfile` y el `docker-compose.yml` **no están en la raíz**: los escribís vosotros en los ejercicios 2 y 3.

## Agenda

| Min | Bloque |
|-----|--------|
| 0–10 | Bienvenida y comprobación del entorno |
| 10–30 | APIs REST + Ejercicio 1 (API en local) |
| 30–55 | Docker: imágenes y contenedores + Ejercicio 2 (Dockerfile) |
| 55–65 | Descanso |
| 65–95 | Docker Compose + Ejercicio 3 (API + PostgreSQL) |
| 95–110 | Reto final |
| 110–120 | Cierre, dudas y siguientes pasos |

## Probar los tests (opcional)

```bash
pip install -r requirements-dev.txt
pytest
```
