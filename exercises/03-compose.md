# Ejercicio 3 · API + PostgreSQL con Docker Compose (≈ 30 min)

**Objetivo:** levantar varios contenedores conectados y conservar los datos.

## Pasos

1. Crea `docker-compose.yml` en la raíz con dos servicios:
   - `db`: imagen `postgres:16-alpine`, con las variables `POSTGRES_USER`, `POSTGRES_PASSWORD` y `POSTGRES_DB` (usa `workshop`, `workshop` y `tareas`)
   - `api`: se construye desde el `Dockerfile` (`build: .`), publica el puerto `8000` y recibe
     `DATABASE_URL=postgresql+psycopg://workshop:workshop@db:5432/tareas`

   > Pista: dentro de la red de Compose, el host de la base de datos es el **nombre del servicio** (`db`), no `localhost`.

2. Levanta todo:

   ```bash
   docker compose up --build
   ```

3. Prueba la API en <http://localhost:8000/docs> y comprueba <http://localhost:8000/salud>.

4. Crea alguna tarea. Luego:

   ```bash
   docker compose down        # borra contenedores
   docker compose up          # los vuelve a crear
   ```

   ¿Siguen tus tareas? Probablemente **no**: los datos viven dentro del contenedor de Postgres.

5. Añade un **volumen** al servicio `db` (`datos_db:/var/lib/postgresql/data`) y declara `volumes: datos_db:` al final del fichero. Repite el paso 4: ahora los datos sobreviven.

6. (Opcional) Añade un `healthcheck` a `db` y `depends_on` con `condition: service_healthy` en `api`, para que la API espere a que la base de datos esté lista.

## Comandos útiles

```bash
docker compose ps            # estado de los servicios
docker compose logs -f api   # logs en vivo de la API
docker compose down -v       # ¡cuidado! borra también los volúmenes
```

## Solución

`solutions/docker-compose.yml`.
