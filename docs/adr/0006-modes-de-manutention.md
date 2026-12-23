# ADR-0006 : Modes de manutention (portage manuel, palettes, mixte)

- **Statut :** accepté (révisé le 2026-12-23 : le portage manuel devient le cas principal)
- **Date :** 2026-12-23

## Contexte

Dans les entrepôts visés (Afrique de l'Ouest), le cas le plus fréquent est le **portage manuel** : des porteurs chargent et déchargent les camions à la main, colis sur l'épaule, sur la tête ou dans les bras. Les marchandises sont surtout des **cartons et des sacs** (riz, ciment, sucre, farine), parfois des bidons, des caisses ou des ballots.

D'autres sites utilisent des **palettes** (chariot élévateur, transpalette) : une palette de 40 cartons franchit la ligne virtuelle en un seul passage. Le produit doit gérer les deux cas, et les opérations mixtes.

## Décision

Chaque opération porte un **mode de manutention** : `MANUEL`, `PALETTE` ou `MIXTE`, choisi par l'utilisateur à l'import (MVP). La détection automatique du mode viendra plus tard.

### Classes détectées

| Classe | Usage |
| --- | --- |
| `carton` | Colis compté |
| `sac` | Colis compté (riz, ciment, sucre, farine...) |
| `colis_autre` | Colis compté : bidon, caisse, ballot. Regroupés au départ pour limiter l'annotation ; séparés plus tard si les clients en ont besoin |
| `personne` | Porteur : sert à associer les colis à celui qui les porte et à gérer les occultations. Jamais identifiée, jamais suivie d'une vidéo à l'autre |
| `palette_chargee` | Comptage en mode palette |
| `palette_vide` | **Ne compte pas** (retour de palettes vides) |
| `chariot_elevateur`, `transpalette` | Contexte : confirme un passage de palette, aide au suivi |
| `diable` | Chariot à deux roues poussé par un porteur : les colis posés dessus sont associés au diable puis au porteur, et comptés un par un |

### Mode MANUEL (cas principal)

1. La ligne de comptage est placée sur le **passage obligé** : porte du camion, rampe ou entrée de l'entrepôt.
2. Chaque colis (`carton`, `sac`, `colis_autre`) est suivi. Il est compté quand il franchit la ligne dans le sens de l'opération (entrant pour une réception, sortant pour une expédition).
3. Chaque colis est **associé au porteur** le plus proche (boîtes qui se chevauchent, trajectoires qui avancent ensemble). Cela permet :
   - de compter correctement un porteur qui transporte **plusieurs colis** à la fois ;
   - de garder le comptage quand le colis est **caché un instant par le corps** du porteur (le suivi du porteur prend le relais) ;
   - d'ignorer les **retours à vide** : un porteur sans colis qui franchit la ligne ne compte pas.
4. Le résultat est donné **par classe** (ex. « 84 sacs, 12 cartons »), avec un niveau de confiance, et la liste des passages douteux (colis vu sur moins de N images, porteur dont la charge n'a pas pu être déterminée) à faire vérifier par un humain.

### Mode PALETTE

1. **Observé** : nombre de tracks `palette_chargee` franchissant la ligne.
2. **Dérivé** : colis = somme des colis par palette, selon la meilleure source disponible :
   - colisage du document (ex. « 3 palettes de 40 cartons ») : **source non indépendante**, signalée comme telle ;
   - étiquette de palette lue par OCR (phase ultérieure) ;
   - estimation visuelle des faces visibles (axe de recherche, phase ultérieure).
3. Le rapprochement compare d'abord au **niveau observable** (palettes déclarées contre palettes observées). Un nombre de colis dérivé n'est **jamais présenté comme observé** : il porte sa source et un niveau de confiance plus faible.

### Mode MIXTE

Les deux comptages tournent en parallèle. Un colis dont la boîte est contenue dans celle d'une `palette_chargee` est rattaché à la palette et **n'est pas compté** comme colis porté (pas de double comptage).

## Conséquences

- **Le jeu de données doit refléter le terrain** : porteurs, sacs et cartons, charges sur la tête et l'épaule, plusieurs porteurs qui se croisent, lumière extérieure forte et contre-jour. Les modèles pré-entraînés (entraînés surtout sur des images occidentales) seront faibles sur ces cas : l'annotation de vidéos locales est indispensable dès le sprint 2.
- Le modèle de données ajoute `Operation.handling_mode` et, sur chaque quantité, sa **nature** (`observee` / `derivee`), sa **source** et sa **classe**.
- Deux questions de recherche explicites (§10 du cahier des charges) : l'association colis-porteur sous occultation, et le comptage visuel des colis sur palette.
- La personne est détectée pour des raisons techniques uniquement. Conformément au §8 du cahier des charges, le système ne mesure jamais la productivité d'un porteur et n'attribue aucun écart à une personne.
