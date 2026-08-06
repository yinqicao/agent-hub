FROM python:3.11-slim
WORKDIR /app
COPY pyproject.toml /app/
COPY worker /app/worker
RUN pip install --no-cache-dir .
CMD ["python", "-m", "worker.main"]
