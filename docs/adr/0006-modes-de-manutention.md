# ADR-0006 : Deux modes de manutention (unitaire et palettisé)

- **Statut :** accepté
- **Date :** 2026-12-23

## Contexte

Selon l'entrepôt, les cartons sont déplacés **un par un** (déchargement manuel) ou **sur palettes** (chariot élévateur, transpalette). Une palette de 40 cartons franchit la ligne virtuelle en un seul passage : compter les passages de cartons ne suffit donc pas. Le produit doit gérer les deux cas, et les opérations mixtes.

## Décision

Chaque opération porte un **mode de manutention** : `UNITAIRE`, `PALETTE` ou `MIXTE`, choisi par l'utilisateur à l'import (MVP). La détection automatique du mode viendra plus tard.

### Classes détectées

| Classe | Usage |
| --- | --- |
| `carton` | Comptage en mode unitaire |
| `palette_chargee` | Comptage en mode palette |
| `palette_vide` | **Ne compte pas** (retour de palettes vides) |
| `chariot_elevateur`, `transpalette` | Contexte : confirme un passage de palette, aide au suivi |
| `personne` | Uniquement pour gérer les occultations ; jamais identifiée, jamais suivie entre vidéos |

### Mode UNITAIRE

Quantité estimée en cartons = nombre de tracks `carton` franchissant la ligne dans le sens « entrant » (réception) ou « sortant » (expédition).

### Mode PALETTE

1. **Observé** : nombre de tracks `palette_chargee` franchissant la ligne.
2. **Dérivé** : cartons = Σ (cartons par palette), selon la meilleure source disponible :
   - colisage du document (ex. « 3 palettes × 40 cartons ») : **source non indépendante**, signalée comme telle ;
   - étiquette de palette lue par OCR (phase ultérieure) ;
   - estimation visuelle des faces visibles (axe de recherche, phase ultérieure).
3. Le rapprochement compare d'abord au **niveau observable** (palettes déclarées vs palettes observées). Un nombre de cartons dérivé n'est **jamais présenté comme observé** : il porte sa source et un niveau de confiance plus faible.

### Mode MIXTE

Les deux comptages tournent en parallèle. Un `carton` dont la boîte est contenue dans celle d'une `palette_chargee` est rattaché à la palette et **n'est pas compté** comme carton unitaire (pas de double comptage).

## Conséquences

- Le jeu de données doit contenir les deux modes, et des palettes vides.
- Le modèle de données ajoute `Operation.handling_mode` et, sur chaque quantité, sa **nature** (`observee` / `derivee`) et sa **source**.
- Le comptage visuel des cartons sur palette devient une question de recherche explicite (§10 du cahier des charges, question 2).
