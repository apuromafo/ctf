# Dockerfile - AV Fashion (app Flask intencionalmente vulnerable, solo educación)
FROM python:3.11-slim

# Evita que Python escriba archivos .pyc y que bufere stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY . .

# Puerto que expone la app (app.py usa 5003)
EXPOSE 5003

# Ejecutar la aplicación
CMD ["python", "app.py"]
