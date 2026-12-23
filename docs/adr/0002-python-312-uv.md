# ADR-0002 : Python 3.12 géré par uv

- **Statut :** accepté
- **Date :** 2026-12-23

## Contexte

La machine de développement a Python 3.15, que PyTorch, PaddleOCR et une partie de l'écosystème ML ne supportent pas encore.

## Décision

Python 3.12 fixé dans `backend/.python-version` et `requires-python`, installé et géré par **uv**. Les dépendances sont verrouillées dans `uv.lock`, commité.

## Conséquences

- Environnement identique sur la machine de développement, en CI et en production.
- Commandes toujours préfixées par `uv run` (ou interpréteur `backend/.venv` sélectionné dans l'éditeur).
- Montée vers 3.13+ à réévaluer quand PyTorch et PaddleOCR la supportent officiellement.
