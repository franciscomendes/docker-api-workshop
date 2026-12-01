# 1. Imagen base: Python ligero
FROM python:3.12-slim

# 2. Carpeta de trabajo dentro del contenedor
WORKDIR /code

# 3. Copiamos primero SOLO las dependencias: así Docker reutiliza la caché
#    y no reinstala todo cada vez que cambiamos el código
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Ahora copiamos el código de la aplicación
COPY app ./app

# 5. Documentamos el puerto en el que escucha la API
EXPOSE 8000

# 6. Comando que se ejecuta al arrancar el contenedor
#    0.0.0.0 es imprescindible: con 127.0.0.1 no sería accesible desde fuera
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
