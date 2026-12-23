# Soacha : Backend

API FastAPI, pipeline vision, documents, rapprochement et agents.

```bash
uv sync --all-extras                       # installer les dépendances, vision comprise
uv run uvicorn soacha.main:app --reload # lancer l'API sur http://localhost:8000/docs
uv run pytest                              # tests
uv run ruff check . && uv run mypy src tests  # qualité
```
