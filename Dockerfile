#imagen de python
FROM python:3.12-slim

#Carpeta de trabajo dentro del contenedor
WORKDIR /app

#Copia e instala las dependencias del proyecto
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#Copia el codigo de la API
COPY api/ ./api/

#Documenta el puerto que utiliza la aplicación
EXPOSE 8000

#Arranca la API y permite recibir conexiones desde fuera del contenedor
CMD ["python", "-m", "uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
