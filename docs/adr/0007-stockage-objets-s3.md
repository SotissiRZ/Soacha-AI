# ADR-0007 : Stockage objets compatible S3 (RustFS en local)

- **Statut :** accepté
- **Date :** 2026-12-23

## Contexte

Le cahier des charges prévoyait MinIO. Lors du sprint 0, les images Docker communautaires de MinIO se sont révélées indisponibles (`pull access denied`) : le projet a restreint sa distribution libre.

## Options étudiées

1. **Image MinIO ancienne / compilée soi-même** : plus de mises à jour de sécurité. Rejeté.
2. **RustFS** (Apache 2.0) : remplaçant direct de MinIO, API S3, console web, activement maintenu (v1.1.0, décembre 2026). Projet plus jeune.
3. **SeaweedFS** (Apache 2.0) : mature, mais configuration des accès S3 plus lourde.
4. **Garage** (AGPL) : licence contraignante.

## Décision

**RustFS** en développement. Le code n'accède au stockage que par l'**API S3 standard** (client boto3 / aioboto3) derrière l'interface `ObjectStorage` : aucune dépendance à RustFS.

## Conséquences

- Remplacer RustFS par SeaweedFS, un vrai S3 ou tout autre service compatible = changer l'URL et les identifiants.
- Avant la production : test de robustesse (coupure brutale, disque plein, gros fichiers vidéo), et comparaison avec SeaweedFS si RustFS montre des faiblesses.
