FROM python:3.11-slim
WORKDIR /app
COPY apps/worker/pyproject.toml /app/
COPY apps/worker/worker /app/worker
RUN pip install --no-cache-dir .
CMD ["python", "-m", "worker.main"]
