# Lab 4 – Inventory Management System
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt inventory.py models.py controllers.py utils.py app.py ./
COPY database ./database

ENV PYTHONUNBUFFERED=1

CMD ["python", "app.py"]
