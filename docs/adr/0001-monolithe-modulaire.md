# ADR-0001 : Monolithe modulaire

- **Statut :** accepté
- **Date :** 2026-12-23

## Contexte

Un seul développeur, un MVP à livrer, un déploiement chez le client sur un serveur unique.

## Options étudiées

1. **Microservices** : déploiement indépendant de chaque brique, mais réseau, versions d'API, observabilité et déploiement à gérer pour chaque service. Coût très élevé pour une personne.
2. **Monolithe modulaire** : un seul code (`backend/src/soacha`), des modules aux frontières nettes (`vision`, `documents`, `reconciliation`, `agents`, `api`), un même code pour l'API et les workers.

## Décision

Monolithe modulaire. Un module n'importe jamais les détails internes d'un autre : il passe par son interface publique et des schémas Pydantic.

## Conséquences

- Un seul dépôt, une seule CI, un seul déploiement.
- Si un module devient un goulot (la vision, par exemple), on pourra l'extraire en service séparé : les frontières propres rendent cela possible.
