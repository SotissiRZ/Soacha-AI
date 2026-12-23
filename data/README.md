# Données

Ce dossier contient les vidéos, images annotées et modèles. **Il n'est pas suivi par Git** (fichiers trop volumineux, parfois confidentiels) : il sera versionné par DVC à partir du sprint 2.

Structure prévue :

```
data/
├── raw/          # vidéos originales, jamais modifiées
├── annotations/  # exports CVAT
├── datasets/     # jeux train / val / test, séparés par vidéo et par site
└── models/       # modèles entraînés + fiche modèle
```

Règle : une vidéo de salariés est une donnée personnelle. Ne jamais la copier hors de ce dossier ou du stockage prévu.
