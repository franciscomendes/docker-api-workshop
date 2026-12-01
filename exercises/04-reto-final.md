# Reto final · Cambia, reconstruye, comprueba (≈ 15 min)

Elige uno (o varios) y resuélvelo con tu stack ya dockerizado:

1. **Nuevo endpoint:** `GET /tareas/pendientes`. ¿Qué comando necesitas para que el contenedor use tu código nuevo?
   (`docker compose up --build`)
2. **Variable de entorno:** haz que el mensaje de `/` use tu nombre leyendo `NOMBRE` y pásala desde `docker-compose.yml`.
3. **Hot reload:** monta `./app` como volumen en el servicio `api` y arranca uvicorn con `--reload` para ver cambios sin reconstruir.
4. **Imagen más pequeña:** compara `docker images` entre `python:3.12` y `python:3.12-slim`.
