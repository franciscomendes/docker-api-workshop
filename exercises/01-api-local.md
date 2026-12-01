# Ejercicio 1 · Tu primera API en local (≈ 15 min)

**Objetivo:** entender qué es una API REST y ejecutarla sin Docker.

## Pasos

1. Crea un entorno virtual e instala las dependencias:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # En Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Arranca la API:

   ```bash
   uvicorn app.main:app --reload
   ```

3. Abre <http://localhost:8000/docs>: es la documentación interactiva (Swagger).

4. Desde `/docs` (o con `curl`) prueba:

   ```bash
   curl http://localhost:8000/
   curl -X POST http://localhost:8000/tareas -H "Content-Type: application/json" -d '{"titulo": "Aprender Docker"}'
   curl http://localhost:8000/tareas
   curl -X PATCH http://localhost:8000/tareas/1 -H "Content-Type: application/json" -d '{"completada": true}'
   curl -X DELETE http://localhost:8000/tareas/1
   ```

## Preguntas para comentar

- ¿Qué verbo HTTP usamos para crear, leer, modificar y borrar?
- ¿Qué código de estado devuelve crear (201)? ¿Y un id que no existe (404)?
- ¿Qué pasa si envías `{"titulo": ""}`? (422: validación automática)

## Reto extra

Añade un endpoint `GET /tareas/pendientes` que devuelva solo las tareas no completadas.
