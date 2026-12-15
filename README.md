# Feladatlista – DevOps CI/CD zárófeladat

Mini REST API (Flask) + teljes CI/CD pipeline GitHub Actions-szel.

## Végpontok
- `GET /health` – állapot és verzió
- `GET /tasks`, `POST /tasks` (`{"title": "..."}`), `POST /tasks/<id>/done`, `DELETE /tasks/<id>`

## Pipeline (`.github/workflows/ci-cd.yml`)
1. **Build & Test** – függőségek, flake8 lint, pytest
2. **Docker image** – build és push a GHCR-be (artifact), címke: commit SHA
3. **Deploy (sandbox)** – image pull, konténer indítás, health check és smoke test

## Helyi futtatás
    pip install -r requirements-dev.txt && pytest
    docker build -t feladatlista . && docker run -p 8000:8000 feladatlista
