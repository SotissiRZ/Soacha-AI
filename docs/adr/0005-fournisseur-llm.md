# ADR-0005 : LLM cloud en développement, local configurable

- **Statut :** accepté
- **Date :** 2026-12-23

## Contexte

La machine de développement (16 Go de RAM, GPU 2 Go) ne fait tourner que de petits modèles locaux, lents et faibles en raisonnement multi-étapes. Certains clients refuseront que leurs données sortent de leurs locaux.

## Décision

- Une interface unique `LLMProvider`, choisie par configuration.
- **Développement** : modèle cloud par API (ex. Claude).
- **Production** : cloud ou local (Ollama) selon le client, après mesure de la qualité sur notre jeu d'évaluation des agents.
- Les LLM ne reçoivent jamais de vidéo brute : uniquement des événements, mesures et extraits de documents.

## Conséquences

- Développement rapide avec un modèle de qualité.
- Il faudra mesurer l'écart de qualité cloud / local avant de proposer le mode 100 % local.
- Les envois au cloud devront être couverts par le contrat client et la déclaration de traitement des données.
