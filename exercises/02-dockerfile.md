# Ejercicio 2 · Dockerizar la API (≈ 25 min)

**Objetivo:** escribir un `Dockerfile`, construir una imagen y ejecutar un contenedor.

## Pasos

1. Para la API local (Ctrl+C) y comprueba que Docker funciona:

   ```bash
   docker --version
   docker run hello-world
   ```

2. En la raíz del proyecto crea un fichero llamado `Dockerfile` que:
   - parta de `python:3.12-slim`
   - use `/code` como directorio de trabajo
   - copie `requirements.txt` e instale las dependencias
   - copie la carpeta `app`
   - arranque con `uvicorn app.main:app --host 0.0.0.0 --port 8000`

   > Pista: copia primero `requirements.txt` y después el código. ¿Por qué? (caché de capas)

3. Construye la imagen y ejecuta el contenedor:

   ```bash
   docker build -t tareas-api .
   docker run --rm -p 8000:8000 tareas-api
   ```

4. Abre <http://localhost:8000/docs>. ¡Tu API corre dentro de un contenedor!

5. Variables de entorno:

   ```bash
   docker run --rm -p 8000:8000 -e ENTORNO=workshop tareas-api
   curl http://localhost:8000/    # fíjate en "entorno"
   ```

6. Explora: en otra terminal ejecuta `docker ps`, `docker logs <id>` y `docker exec -it <id> sh`.

## Preguntas para comentar

- ¿Qué diferencia hay entre **imagen** y **contenedor**?
- ¿Por qué hace falta `0.0.0.0` y `-p 8000:8000`?
- Crea una tarea, para el contenedor y lánzalo de nuevo: ¿sigue ahí? (Spoiler: no, usamos SQLite dentro del contenedor.)

## Solución

`solutions/Dockerfile` (cópialo solo si te atascas) y `solutions/.dockerignore`.
