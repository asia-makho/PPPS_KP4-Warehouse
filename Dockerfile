FROM python:3.15-slim
WORKDIR /app
COPY main.py warehouse.py ./
CMD ["python", "main.py"]