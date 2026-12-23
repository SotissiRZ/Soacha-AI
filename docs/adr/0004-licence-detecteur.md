# ADR-0004 : Choix du détecteur et licence

- **Statut :** accepté (à réévaluer avant la première vente)
- **Date :** 2026-12-23

## Contexte

Ultralytics YOLO est le plus simple à apprendre et à entraîner, mais il est publié sous **AGPL-3.0** : distribuer ou exposer en service un logiciel qui l'intègre impose de publier son code source, sauf licence entreprise payante.

## Options étudiées

1. **Ultralytics YOLO** : documentation excellente, entraînement en quelques lignes. Licence AGPL.
2. **RT-DETR / D-FINE** (Apache 2.0) : usage commercial libre, un peu plus exigeants à entraîner.
3. **YOLOX** (Apache 2.0) : plus ancien, moins maintenu.

## Décision

- R&D et apprentissage avec **Ultralytics YOLO**.
- Tout détecteur passe par l'interface `Detector` : le reste du code ne dépend pas d'Ultralytics.
- Avant tout déploiement commercial : comparaison mesurée avec RT-DETR ou D-FINE sur notre jeu de test, puis décision (changer de modèle ou acheter la licence).

## Conséquences

- Changer de détecteur = une nouvelle implémentation de `Detector` + un réentraînement, rien d'autre.
- Les annotations (format COCO/YOLO) restent réutilisables quel que soit le modèle.
