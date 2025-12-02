# Usamos imagen oficial de Python
FROM python:3.12-slim

WORKDIR /app

# Copiar requirements y main
COPY requirements.txt .
COPY main.py .
COPY tests/ ./tests

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Exponer puerto
EXPOSE 8888

# Comando por defecto
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8888", "--reload"]
