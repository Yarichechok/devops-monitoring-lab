# DevOps Monitoring Lab

Small FastAPI service for a junior DevOps practice project. It runs in Docker, has a health endpoint, basic tests, Docker Compose, GitHub Actions CI, and simple logs/monitoring.

## What is inside

- `app/main.py` - FastAPI app.
- `tests/test_app.py` - basic endpoint tests.
- `Dockerfile` - builds and runs the service.
- `docker-compose.yml` - starts the app and configures a container healthcheck.
- `healthcheck.sh` - checks service availability with `curl`.
- `.github/workflows/ci.yml` - runs tests and checks the Docker image in GitHub Actions.

## Endpoints

- `GET /` - basic welcome response.
- `GET /health` - service health status.
- `GET /metrics` - simple monitoring values: uptime and request count.

Example health response:

```json
{
  "status": "ok",
  "service": "devops-monitoring-lab",
  "timestamp": "2026-06-28T10:00:00+00:00"
}
```

## Run locally with Python

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Open:

```bash
curl http://localhost:8000/health
```

## Run with Docker

```bash
docker build -t devops-monitoring-lab .
docker run --rm -p 8000:8000 devops-monitoring-lab
```

Check health:

```bash
./healthcheck.sh
```

If needed, pass another URL:

```bash
./healthcheck.sh http://localhost:8000/health
```

## Run with Docker Compose

```bash
docker compose up --build
```

In another terminal:

```bash
./healthcheck.sh
docker compose ps
docker compose logs -f app
```

Stop:

```bash
docker compose down
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

## CI/CD

GitHub Actions workflow is in `.github/workflows/ci.yml`.

It does four simple checks:

1. Installs Python dependencies.
2. Runs `pytest`.
3. Builds the Docker image.
4. Starts the container and calls `/health` with `curl`.

There is no production deployment here. This is intentionally a small lab project focused on Docker, healthchecks, logs, and CI basics.

## Monitoring and logs

Basic monitoring is available through:

- `/health` for service availability.
- `/metrics` for uptime and request count.
- Docker Compose health status via `docker compose ps`.
- Application logs via `docker compose logs -f app`.

Compose also limits json-file logs to 3 files of 10 MB each.
