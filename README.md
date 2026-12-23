<p align="center"><img src="docs/assets/logo.png" alt="Soacha" width="280"></p>

# Soacha

*Soacha* signifie « chasseur » en mooré. La plateforme piste les écarts entre ce que disent les documents d'une entreprise et ce que montrent ses caméras.

Soacha analyse les vidéos des opérations d'entrepôt (réception, expédition), compte les marchandises, les compare aux documents commerciaux et aide à enquêter sur les écarts, preuves à l'appui.

> Statut : sprint 0 (fondations). Premier jalon : V0.1, moteur de vision (détection, suivi, comptage).

## Documentation

| Document | Contenu |
| --- | --- |
| [Cahier des charges](docs/cahier-des-charges.md) | Ce que le produit doit faire |
| [Spécifications techniques et méthodes](docs/specifications-techniques.md) | Comment on le construit |
| [Décisions d'architecture](docs/adr/) | Les choix techniques et leurs raisons |

## Prérequis

- [uv](https://docs.astral.sh/uv/) (installe aussi Python 3.12)
- Docker Desktop
- Git

## Démarrage

```bash
# 1. Configuration locale
cp .env.example .env

# 2. Services : PostgreSQL (port 5433), Redis, stockage S3
docker compose --env-file .env -f infra/docker-compose.yml up -d

# 3. Backend
cd backend
uv sync --all-extras    # --all-extras : inclut la vision (PyTorch CPU, OpenCV, YOLO)
uv run pre-commit install --config ../.pre-commit-config.yaml
uv run uvicorn soacha.main:app --reload
```

- API et documentation interactive : http://localhost:8000/docs
- Console du stockage S3 : http://localhost:9001/rustfs/console/ (identifiants dans `.env`)

## Vérifications

Depuis `backend/` :

```bash
uv run ruff format .        # mise en forme
uv run ruff check .         # lint
uv run mypy src tests       # typage
uv run pytest               # tests et couverture
```

Les mêmes vérifications tournent automatiquement avant chaque commit (pre-commit) et à chaque push (GitHub Actions).

## Structure

```
backend/   API, vision, documents, rapprochement, agents (Python)
docs/      cahier des charges, spécifications, ADR
infra/     Docker Compose et configuration des services
data/      vidéos et jeux de données (hors Git)
```

## Conventions

- Branches courtes depuis `main` (`feat/...`, `fix/...`), fusion par Pull Request.
- Messages de commit au format [Conventional Commits](https://www.conventionalcommits.org/fr/) : `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.
- Toute décision technique structurante fait l'objet d'un ADR (modèle : `docs/adr/0000-modele.md`).
- Rédaction sobre : pas de tirets longs, pas d'emojis ni de symboles décoratifs.
