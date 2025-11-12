# Usamos una imagen ligera de Python
FROM python:3.10-slim

# Establecemos el directorio de trabajo
WORKDIR /app

# Copiamos el archivo de requisitos
COPY requirements.txt .

# Instalamos las dependencias (pymongo)
RUN pip install -r requirements.txt

# Copiamos el script de Python
COPY storage_system.py .

# Comando por defecto
CMD ["python", "storage_system.py"]