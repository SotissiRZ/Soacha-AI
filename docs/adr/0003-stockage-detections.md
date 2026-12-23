# ADR-0003 : Détections brutes en Parquet, événements en PostgreSQL

- **Statut :** accepté
- **Date :** 2026-12-23

## Contexte

Une vidéo d'une heure analysée à 10 images/s avec une dizaine d'objets visibles produit plusieurs centaines de milliers de détections. Les écrans et les agents n'ont besoin que des trajectoires (tracks) et des événements (passages de ligne).

## Décision

- **Détections brutes** (boîte, classe, confiance, track_id, horodatage) : un fichier **Parquet** par analyse, dans le stockage S3.
- **Tracks, événements, écarts, preuves** : **PostgreSQL**.
- Chaque analyse enregistre la version du modèle, sa configuration et la version du code.

## Conséquences

- La base reste légère et rapide.
- Les détections restent disponibles pour rejouer un comptage, auditer un résultat ou réentraîner un modèle.
- On lit le Parquet avec pandas / pyarrow (ou DuckDB pour des requêtes ponctuelles).
