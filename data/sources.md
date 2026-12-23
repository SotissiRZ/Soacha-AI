# Sources des données

Chaque fichier de `data/raw/` est tracé ici : origine, licence, contenu et comptage de référence. Une donnée sans origine connue n'entre pas dans un jeu d'entraînement ou d'évaluation.

## Vidéos de prototypage (Pexels)

Licence Pexels : utilisation gratuite, y compris commerciale, modification autorisée, attribution non obligatoire. Interdit : revendre la vidéo telle quelle, laisser entendre qu'une personne filmée cautionne le produit.

Ces vidéos servent à construire et tester le pipeline. Elles ne remplacent pas des vidéos d'un vrai site pilote : plans courts, souvent filmés à la main, peu de contexte ouest-africain, pas les angles d'une caméra de surveillance.

Téléchargées le 2026-12-23, dans `data/raw/pexels/`. Le préfixe du nom de fichier donne le mode de manutention (voir ADR-0006).

### Portage manuel (cas principal)

| Fichier | Contenu | Caméra | Format | Passages de référence |
| --- | --- | --- | --- | --- |
| `manuel_dechargement-sacs-pickup-vue-dessus_pexels-6160052.mp4` | Sacs déchargés d'un pick-up et portés jusqu'à une pile | Vue du dessus (drone qui dérive lentement) | 1280x720, 24 i/s, 21,3 s | Ligne entre pick-up et pile ; **3 sacs** vers la pile (vers 5 s, 11 s, 18 s) ; 1 porteur, 1 sac par trajet ; un 4e sac franchit la ligne avant le début de la vidéo, non compté ; 3 retours à vide, non comptés. Vérifié par 2 personnes |
| `manuel_chargement-sacs-ciment-pickup_pexels-3365496.mp4` | Sacs de ciment posés sur les fourches d'un chariot élévateur, transférés à la main dans la benne d'un pick-up ; un 2e homme arrive avec un diable de caisses ; extérieur, soleil fort | Fixe | 1280x720, 30 i/s, 30,8 s | Ligne au bord de la benne, entre fourches et pick-up ; **environ 5 sacs** vers la benne (vers 8 s, 12 s, 15,5 s, 21 s, 23 s) ; un 6e en cours à la fin (30,7 s), non compté ; caisses du diable non chargées pendant la vidéo. **Difficile** : l'homme est souvent caché derrière la pile au moment du dépôt, incertitude de plus ou moins 1. Compté par l'assistant, à confirmer |
| `manuel_dechargement-cartons-camionnette_pexels-5043689.mp4` | Un porteur décharge des cartons et les empile | Fixe | 1280x720, 30 i/s, 16,8 s | Ligne entre l'arrière de la camionnette et la pile ; **1 carton** vers la pile (vers 10 à 11 s) ; au début, un carton apporté avant la vidéo est posé sur la pile, non compté ; porteur caché derrière la portière de 3,5 à 9,5 s. Compté par l'assistant, à confirmer |
| `manuel_dechargement-cartons-camionnette-equipe_pexels-6169116.mp4` | Un homme sort des cartons d'une camionnette et les empile sur un diable ; une femme enregistre sur une tablette sans porter | Fixe | 1280x720, 25 i/s, 25,8 s | Ligne au premier plan, entre camionnette et entrepôt ; **3 cartons en un seul passage de diable** (vers 21 à 25 s). Détail : 2 cartons sortis de la camionnette vers 5 s et 15 s, posés sur un diable qui en portait déjà un. Compté par l'assistant, à confirmer |
| `manuel_porteur-deux-cartons_pexels-6170605.mp4` | Un porteur charge deux cartons à la fois dans une camionnette | Fixe | 1280x720, 25 i/s, 8,4 s | Ligne entre les cartons au sol et la camionnette ; **2 cartons en un seul passage**, sens pile vers camionnette (chargement, vers 5 à 6 s) ; la pile de 3 cartons au premier plan ne bouge pas. Compté par l'assistant, à confirmer |

### Palettes

| Fichier | Contenu | Caméra | Format | Passages de référence |
| --- | --- | --- | --- | --- |
| `palette_chargement-camion_pexels-32838797.mp4` | Chariot élévateur chargeant des palettes dans un camion | Mobile | 3840x2160, 30 i/s, 14,9 s | à compter |
| `palette_cour-stockage-vue-haute_pexels-2745883.mp4` | Chariot élévateur déplaçant des palettes, vue en hauteur | Fixe, légers mouvements | 1280x720, 25 i/s, 39,0 s | à compter |

### Convoyeurs (cas secondaire)

| Fichier | Contenu | Caméra | Format | Passages de référence |
| --- | --- | --- | --- | --- |
| `convoyeur_colis-sacs_pexels-4156510.mp4` | Colis sur convoyeur, cartons et sacs mélangés | Presque fixe | 1280x720, 30 i/s, 27,8 s | à compter |
| `convoyeur_cartons_pexels-5903898.mp4` | Nombreux cartons sur convoyeur de tri | Presque fixe | 1280x720, 30 i/s, 20,3 s | à compter |

### Pages d'origine

- <https://www.pexels.com/video/high-angle-shot-of-men-unloading-the-truck-6160052/>
- <https://www.pexels.com/video/a-man-loading-cement-on-a-delivery-truck-3365496/>
- <https://www.pexels.com/video/video-of-man-unloading-boxes-from-truck-5043689/>
- <https://www.pexels.com/video/workers-unloading-a-delivery-truck-6169116/>
- <https://www.pexels.com/video/adult-loading-a-delivery-truck-6170605/>
- <https://www.pexels.com/video/efficient-warehouse-forklift-loading-outdoors-32838797/>
- <https://www.pexels.com/video/a-worker-transferring-goods-in-a-forklift-2745883/>
- <https://www.pexels.com/video/packages-moving-on-a-conveyor-belt-4156510/>
- <https://www.pexels.com/video/packages-moving-on-a-conveyor-belt-5903898/>

## Comment remplir la colonne « Passages de référence »

Pour chaque vidéo, regarder au ralenti (VLC : Lecture, Vitesse, Plus lent) et noter :

1. **où l'on placerait la ligne de comptage** : le passage obligé entre le véhicule et la pile (ex. « ligne verticale entre l'arrière du pick-up et la pile de sacs ») ;
2. **le nombre de colis qui la franchissent**, par classe (cartons, sacs, autres) et par sens. Un porteur qui porte deux cartons compte pour deux cartons. Un porteur qui revient à vide ne compte pas ;
3. **les cas douteux** (colis caché, porteur qui hésite, colis posé sur la ligne).

Compter deux fois. Si les deux comptages diffèrent, recompter une troisième fois.

Attention : on compte les **passages pendant la vidéo**, pas le stock visible. Une pile qui contient 10 sacs à la fin n'en a pas forcément reçu 10 pendant la vidéo.

Exemple de saisie : `ligne verticale entre pick-up et pile ; 9 sacs, sens pick-up vers pile ; 1 sac caché par un porteur, compté`.

Ce comptage manuel est la vérité de référence : le comptage automatique sera mesuré contre lui (erreur absolue moyenne, MAE).
