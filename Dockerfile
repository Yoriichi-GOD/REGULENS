FROM node:22-bookworm-slim AS ui
WORKDIR /build/frontend
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 REGULENS_DATA=/data
RUN apt-get update && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.lock ./
RUN pip install --no-cache-dir -r requirements.lock
COPY backend backend
COPY scripts scripts
COPY policies policies
COPY benchmarks benchmarks
COPY docs/sources docs/sources
COPY --from=ui /build/frontend/dist frontend/dist
RUN useradd -m regulens && mkdir /data .runtime data && chown -R regulens:regulens /app /data
USER regulens
CMD ["sh","-c","python scripts/seed_demo.py && uvicorn backend.main:app --host 0.0.0.0 --port 8080"]
