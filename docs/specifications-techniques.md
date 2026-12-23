# Soacha : Spécifications techniques et méthodes de développement

Décembre 2026 · Complément au *Cahier des charges fonctionnel et technique v1.0*

Ce document fixe **comment** on construit Soacha : la stack, les règles techniques, les méthodes de travail et le parcours d'apprentissage. Le cahier des charges reste la référence pour **quoi** construire.

---

## 1. Contraintes de départ

| Contrainte | Constat | Conséquence |
| --- | --- | --- |
| GPU de développement | NVIDIA MX330, 2 Go VRAM | Pas d'entraînement en local. Entraînement sur GPU cloud gratuit (Kaggle : ~30 h/semaine, Colab). Inférence locale optimisée CPU. |
| CPU | Intel Core i7 11e gén. (iGPU Iris Xe) | Inférence via **OpenVINO** (optimisé Intel) ou ONNX Runtime : souvent plus rapide que le MX330. |
| RAM | 16 Go | LLM local limité à de petits modèles (3-8 B quantifiés), lents et moyens en raisonnement. |
| Python installé | 3.15 | Trop récent pour PyTorch / PaddleOCR. On fixe **Python 3.12** par projet via `uv`. |
| Équipe | À confirmer (supposé : 1 développeur en apprentissage) | Architecture simple, peu de services, automatisation maximale. |
| Cible | Entrepôts en Afrique | Coupures réseau/courant, matériel modeste, d'où le choix local-first, traitement par lots, reprise sur erreur. |

---

## 2. Principes d'ingénierie

Ce sont les règles qu'une équipe expérimentée applique. On les tient dès le premier commit.

1. **Monolithe modulaire, pas de microservices.** Un seul code backend, découpé en modules aux frontières nettes (`vision`, `documents`, `reconciliation`, `agents`, `api`). Les microservices multiplient la complexité sans bénéfice à cette taille.
2. **Interfaces avant implémentations.** Le détecteur, l'OCR, le LLM et le stockage sont derrière une interface Python (`Protocol`). On peut remplacer YOLO par RT-DETR, ou Claude par Ollama, sans toucher au reste.
3. **Contrats de données explicites.** Toute donnée qui circule entre modules est un schéma Pydantic typé et versionné. Pas de dictionnaires libres.
4. **Déterministe d'abord, LLM en dernier.** Si une règle ou un calcul suffit, pas de LLM. Le LLM ne produit jamais un chiffre : il cite des chiffres calculés ailleurs.
5. **Mesurer avant d'optimiser, mesurer avant d'affirmer.** Chaque brique ML a un jeu d'évaluation et une métrique suivie dans le temps.
6. **Reproductibilité.** Même code + mêmes données + même configuration = même résultat. Versions figées, données versionnées, expériences tracées.
7. **Sécurité dès la conception.** Isolation des organisations, moindre privilège, secrets hors du code, contenu des documents traité comme non fiable.
8. **Petits incréments livrables.** Chaque sprint produit quelque chose qui tourne et qu'on peut montrer.

---

## 3. Stack technique recommandée

Les lignes marquées (*) modifient le cahier des charges.

### 3.1 Socle et outillage

| Besoin | Choix | Pourquoi |
| --- | --- | --- |
| Langage | Python 3.12 | Compatibilité totale avec l'écosystème ML. |
| Gestion projet / dépendances | **uv** (*) | Remplace pip + venv + pyenv. Rapide, fichier de verrouillage `uv.lock` reproductible. Standard actuel. |
| Qualité de code | **Ruff** (lint + format), **mypy** (types) | Un seul outil rapide pour le style ; les types attrapent les bugs avant l'exécution. |
| Hooks Git | **pre-commit** | Ruff, mypy et détection de secrets avant chaque commit. |
| Tests | **pytest**, pytest-cov, **testcontainers** | Tests d'intégration contre un vrai PostgreSQL jetable. |
| Conteneurs | Docker Compose | Tout l'environnement démarre en une commande. |
| CI | **GitHub Actions** | Lint + types + tests à chaque push et PR. |

### 3.2 Backend

| Besoin | Choix | Pourquoi |
| --- | --- | --- |
| API | FastAPI | Async, typage, documentation OpenAPI automatique. |
| Validation | Pydantic v2 | Contrats de données, configuration (`pydantic-settings`). |
| ORM / migrations | **SQLAlchemy 2.0 + Alembic** | Standard de l'industrie ; migrations versionnées du schéma. |
| Base de données | PostgreSQL 16 + pgvector | Relationnel + recherche vectorielle dans un seul moteur. |
| Multi-organisation | `organization_id` partout + **Row-Level Security PostgreSQL** (*) | L'isolation est garantie par la base elle-même, pas seulement par le code. |
| Tâches longues | **Celery + Redis** (*) | L'analyse d'une vidéo prend des minutes : elle ne peut pas tourner dans une requête HTTP. File de tâches, reprise, suivi de progression. |
| Stockage objets | RustFS, compatible S3 (voir ADR-0007) | Vidéos, images extraites, documents, fichiers de détections. |
| Authentification | OAuth2 + JWT, hachage **Argon2** | Ne jamais inventer sa propre cryptographie ; bibliothèques éprouvées uniquement. |
| Logs | **structlog** (JSON) | Logs structurés, filtrables, avec `organization_id` et `trace_id`. |

### 3.3 Vision par ordinateur

| Besoin | Choix | Pourquoi |
| --- | --- | --- |
| Lecture vidéo | **FFmpeg** (via PyAV) + OpenCV | FFmpeg pour découper, réencoder, extraire ; OpenCV pour le traitement image. |
| Détection | Ultralytics YOLO (modèle *nano* / *small*) derrière une interface `Detector` | Courbe d'apprentissage la plus douce. AGPL acceptable en R&D interne. |
| Alternative commerciale | **RT-DETR / D-FINE** (Apache 2.0) (*) | À évaluer avant toute commercialisation (décision ADR-0004). |
| Tracking + comptage | **supervision** (Roboflow, MIT) (*) | Fournit ByteTrack, `LineZone` (ligne virtuelle), zones polygonales et annotateurs. Évite de réécrire ce qui existe. |
| Inférence locale | Export **ONNX puis OpenVINO** (*) | Exploite le CPU Intel ; même modèle déployable chez un client sans GPU. |
| Annotation | **CVAT** (auto-hébergé, Docker) (*) | Annotation vidéo avec interpolation entre images : indispensable pour le tracking. |
| Versionnement des données | **DVC** (*) | Git pour les datasets et les modèles (stockage S3 ou Google Drive). |
| Suivi d'expériences | **MLflow** (*) | Chaque entraînement : paramètres, métriques, modèle produit. On sait toujours d'où vient un modèle. |
| Entraînement | Kaggle / Colab (GPU T4) | Gratuit, suffisant pour YOLO nano/small. |

**Règle de stockage.** Une vidéo d'1 h à 10 images/s produit des centaines de milliers de détections. Les **détections brutes vont en fichiers Parquet dans le stockage S3** ; seuls les **tracks et événements** (passages de ligne) vont dans PostgreSQL (*).

### 3.4 Documents

| Besoin | Choix | Pourquoi |
| --- | --- | --- |
| PDF natifs (texte sélectionnable) | **Docling** ou pdfplumber (*) | Pas besoin d'OCR quand le texte existe : plus rapide et sans erreur. |
| PDF scannés, photos | PaddleOCR | Bon sur documents imprimés, fonctionne hors ligne. |
| Excel / CSV / DOCX | pandas, openpyxl, python-docx | Lecture directe. |
| Extraction des champs | Règles + gabarits par fournisseur, puis LLM en option avec **sortie structurée validée par Pydantic** | Le LLM peut proposer, le schéma et l'humain valident. |

### 3.5 Agents et LLM

| Besoin | Choix | Pourquoi |
| --- | --- | --- |
| Orchestration | LangGraph | Graphe d'états explicite, reprise, validation humaine intégrée. **Introduit en phase 6 seulement.** |
| Accès aux modèles | Interface `LLMProvider` unique | Bascule cloud ↔ local par configuration. |
| Modèle de développement | API cloud (ex. Claude Sonnet / Haiku) (*) | Votre machine ne fait pas tourner un LLM local de qualité suffisante pour l'investigation. |
| Modèle local | Ollama (petits modèles) | Option pour clients exigeant zéro sortie de données ; qualité à mesurer. |
| Traces des agents | **Langfuse** (auto-hébergeable) (*) | Voir chaque appel LLM, coût, latence, entrées/sorties. Alimente l'entité `AgentExecution`. |
| Recherche documentaire (RAG) | pgvector + modèle d'embedding multilingue | Pas de base vectorielle séparée à maintenir. |

### 3.6 Frontend

| Besoin | Choix | Pourquoi |
| --- | --- | --- |
| Framework | Next.js + **TypeScript** | Typage de bout en bout. |
| UI | Tailwind CSS + **shadcn/ui** | Composants accessibles, sans dépendance lourde. |
| Données serveur | **TanStack Query** | Cache, rechargement, états de chargement. |
| Client API | **Généré depuis l'OpenAPI** de FastAPI (openapi-typescript) (*) | Le front et le back ne peuvent pas diverger silencieusement. |
| Lecteur vidéo | `<video>` HTML5 + calque `<canvas>` | Superposition des boîtes et de la ligne de comptage. |

### 3.7 Déploiement

Docker Compose sur **un serveur unique chez le client** (on-premise), avec **Caddy** en reverse proxy (HTTPS automatique). Sauvegardes PostgreSQL et du stockage S3 planifiées. C'est cohérent avec le local-first et avec la réalité des connexions.

---

## 4. Spécifications techniques clés

### 4.1 Architecture du dépôt (révisée)

```
soacha/
├── backend/
│   ├── pyproject.toml
│   ├── src/soacha/
│   │   ├── core/            # config, logs, sécurité, erreurs
│   │   ├── db/              # modèles SQLAlchemy, session, RLS
│   │   ├── storage/         # interface + implémentation S3
│   │   ├── vision/          # detector, tracker, counting, pipeline
│   │   ├── documents/       # parsing, ocr, extraction, validation
│   │   ├── reconciliation/  # comparaison déclarée / estimée / confirmée
│   │   ├── agents/          # supervisor, investigation, verification, reporting
│   │   ├── llm/             # interface LLMProvider + implémentations
│   │   ├── api/             # routes FastAPI
│   │   └── workers/         # tâches Celery
│   ├── migrations/          # Alembic
│   └── tests/{unit,integration,evaluation}/
├── ml/
│   ├── configs/             # configurations d'entraînement
│   ├── notebooks/           # exploration, entraînement Kaggle/Colab
│   └── evaluation/          # scripts de mesure (MAE, IDF1, CER, etc.)
├── data/                    # suivi par DVC, jamais par Git
├── frontend/
├── infra/                   # docker-compose, Caddy, scripts
├── docs/
│   ├── adr/                 # décisions d'architecture
│   └── runbooks/            # procédures d'exploitation
└── .github/workflows/
```

Cela règle le point « À aligner » du cahier des charges : le tracking est un module de `vision/`, pas un agent (c'est du code déterministe, pas un raisonnement).

### 4.2 Pipeline vidéo (V0.1)

```
Import -> validation (format, durée, codec) -> stockage S3
      -> tâche Celery : décodage FFmpeg à N img/s (configurable, défaut 10)
      -> Detector (YOLO, ONNX/OpenVINO) -> Tracker (ByteTrack)
      -> LineZone : événements de passage (track_id, sens, horodatage)
      -> détections -> Parquet ; tracks + événements -> PostgreSQL
      -> statut de la vidéo + métriques de traitement
```

Exigences :
- **Idempotence** : relancer une analyse sur la même vidéo avec la même configuration donne le même résultat et n'insère pas de doublons.
- **Traçabilité** : chaque résultat enregistre la version du modèle, sa configuration et la version du code.
- **Reprise** : une tâche interrompue (coupure de courant) reprend ou se relance proprement.
- **Configuration par caméra** : position de la ligne, zone d'intérêt, sens « entrant ».

### 4.3 Contrat de preuve (règle anti-hallucination)

C'est la spécification qui rend la « règle absolue » du cahier des charges vérifiable par le code :

1. Toute preuve (séquence vidéo, document, mesure) existe en base avec un identifiant.
2. Les agents LLM **ne peuvent citer que des identifiants** obtenus via leurs outils.
3. L'agent Verification (déterministe) contrôle chaque citation : l'identifiant existe, appartient à l'organisation, et le chiffre cité correspond à la valeur en base.
4. Une réponse qui échoue au contrôle est rejetée ou marquée « non vérifiée ». Elle n'est jamais affichée comme fiable.

### 4.4 Sécurité des agents

- Outils des agents **en lecture seule**. La seule écriture permise est un brouillon de rapport.
- Le texte des documents est passé au LLM comme **donnée délimitée**, jamais comme instruction.
- Toute action sensible (envoi d'alerte, clôture d'un écart) passe par une **validation humaine** (fonction *interrupt* de LangGraph).
- Chaque exécution d'agent est journalisée : entrées, outils appelés, sorties, coût, durée.

### 4.5 API

- Versionnée (`/api/v1/...`), erreurs au format standard RFC 9457 (*Problem Details*).
- Tâches longues : `POST` renvoie `202 Accepted` + identifiant de tâche ; le statut se consulte ensuite.
- Pagination par curseur pour les listes volumineuses (détections, événements).
- Accès aux vidéos par **URL présignées** S3 à durée limitée.

---

## 5. Méthodes de développement

### 5.1 Organisation du travail

| Pratique | Mise en œuvre |
| --- | --- |
| Cycle | **Sprints de 2 semaines** : planification, développement, démo, rétrospective (même seul : 15 min d'écrit). |
| Suivi | **GitHub Projects** (tableau Kanban) + Issues. Une issue = un résultat vérifiable. |
| Branches | *Trunk-based* : `main` toujours fonctionnel, branches courtes (`feat/...`, `fix/...`) fusionnées par Pull Request. |
| Commits | **Conventional Commits** (`feat:`, `fix:`, `docs:`, `test:`, `refactor:`). Permet le changelog automatique. |
| Revue de code | Toute PR est relue avant fusion (je peux jouer ce rôle). La CI doit être verte. |
| Versions | **SemVer** + tags Git (`v0.1.0` = moteur de vision). |
| Décisions | **ADR** (*Architecture Decision Records*) dans `docs/adr/` : contexte, options, décision, conséquences. |

### 5.2 Definition of Done

Une tâche est terminée quand :
- [ ] le code est fusionné dans `main` via PR relue ;
- [ ] lint, types et tests passent en CI ;
- [ ] les tests couvrent le nouveau comportement ;
- [ ] la documentation (README, ADR, docstrings publiques) est à jour ;
- [ ] pour une brique ML, la métrique est mesurée sur le jeu d'évaluation et consignée dans MLflow.

### 5.3 Stratégie de tests

| Niveau | Contenu | Exemple |
| --- | --- | --- |
| Unitaires | Logique pure, rapide | Calcul d'écart, franchissement de ligne sur trajectoires synthétiques. |
| Intégration | Base, stockage, API réels (testcontainers) | Import vidéo, tâche, événements en base. |
| Évaluation ML | Jeu de référence annoté, seuils de non-régression | MAE du comptage ≤ valeur précédente. |
| Évaluation agents | Questions de référence + preuves attendues | 0 % de citation invalide ; taux de bonnes conclusions. |
| Bout en bout | Parcours utilisateur (Playwright) | Importer, voir l'écart, ouvrir la séquence. |

### 5.4 Pratiques ML (MLOps)

1. **Séparation stricte** entraînement / validation / test, **par vidéo et par site**, jamais par image. Sinon les scores sont gonflés artificiellement.
2. **Jeu de test figé** et versionné (DVC). On ne l'utilise jamais pour régler les hyperparamètres.
3. **Baseline d'abord** : mesurer le modèle pré-entraîné *avant* d'entraîner quoi que ce soit.
4. **Analyse d'erreurs** : regarder les échecs (occultations, nuit, contre-jour), pas seulement le score global.
5. **Fiche modèle** (*model card*) pour chaque modèle mis en service : données, métriques, limites connues.

---

## 6. Feuille de route révisée

Hypothèse : un développeur, à temps plein ou presque. Environ **6 mois** pour le MVP complet, au lieu de 12 semaines.

| Sprint | Livrable | Ce que vous apprenez |
| --- | --- | --- |
| **S0** (sem. 1-2) | Dépôt, uv, Ruff, pre-commit, CI, Docker Compose (Postgres, Redis, stockage S3), premiers ADR. **Démarches site pilote + premières vidéos.** | Git avancé, packaging Python, Docker, CI/CD. |
| **S1** (sem. 3-4) | Pipeline vidéo de base : YOLO pré-entraîné + ByteTrack + ligne virtuelle sur vidéo de test. **Mesure baseline.** | Détection d'objets, tracking, IoU, métriques mAP / MAE. |
| **S2** (sem. 5-6) | Annotation CVAT, dataset versionné DVC, premier entraînement Kaggle, suivi MLflow. | Annotation, transfer learning, surapprentissage, MLOps. |
| **S3** (sem. 7-8) | Export ONNX/OpenVINO, pipeline en tâche Celery, stockage Parquet/Postgres. **Livraison V0.1** | Optimisation d'inférence, files de tâches, modélisation de données. |
| **S4** (sem. 9-10) | API FastAPI : auth, organisations, RLS, import vidéo, migrations Alembic. | API REST, sécurité, multi-tenant, SQL avancé. |
| **S5** (sem. 11-12) | Documents : parsing PDF, OCR, extraction, interface de correction (API). | OCR, extraction d'information, validation de schémas. |
| **S6** (sem. 13-14) | Rapprochement déterministe + entités Discrepancy / Evidence. **Livraison V0.2** | Conception de règles métier, tests orientés propriétés. |
| **S7** (sem. 15-16) | Frontend : connexion, vidéos avec superposition, écarts. | TypeScript, React, Next.js, client API typé. |
| **S8** (sem. 17-18) | Agent d'investigation (LangGraph) + contrat de preuve + Langfuse. | LLM, tool calling, agents, évaluation de LLM. |
| **S9** (sem. 19-20) | RAG documentaire + rapports d'audit + validation humaine. **Livraison V0.3** | Embeddings, recherche vectorielle, RAG. |
| **S10-S12** (sem. 21-26) | Tests sur site pilote, mesures, durcissement sécurité, déploiement on-premise. **Livraison MVP v1.0** | Exploitation, observabilité, retours utilisateurs. |

---

## 7. Parcours d'apprentissage

### 7.1 Comment on travaille ensemble

Pour que vous appreniez vraiment, et pas seulement que le projet avance :

- **Je joue le rôle de *tech lead*.** J'explique le concept, je propose la conception, vous validez.
- **Vous écrivez le cœur de chaque module.** Je fournis l'ossature, les tests, et je relis votre PR comme le ferait un senior.
- **Je génère directement ce qui n'apprend rien** : configuration, code répétitif, fichiers d'infrastructure, que j'explique ensuite.
- **Chaque sprint se termine par un court bilan écrit** : ce que j'ai compris, ce qui reste flou. On revient sur les points flous.

### 7.2 Fondamentaux à acquérir

| Domaine | Notions essentielles |
| --- | --- |
| Python professionnel | Typage, `Protocol`, dataclasses / Pydantic, async, gestion d'erreurs, packaging. |
| Génie logiciel | Tests, injection de dépendances, architecture en couches, principes SOLID (avec mesure). |
| Vision | Convolution, détection une étape vs deux étapes, IoU, NMS, mAP, filtre de Kalman (tracking). |
| Deep Learning | Transfer learning, augmentation de données, surapprentissage, courbes d'apprentissage. |
| Données | SQL, index, transactions, modélisation relationnelle, RLS. |
| LLM / agents | Tokens, *prompting*, sorties structurées, *tool calling*, RAG, évaluation, injection de prompt. |
| Exploitation | Docker, CI/CD, logs, sauvegardes, sécurité applicative (OWASP Top 10). |

### 7.3 Ressources de référence

- Documentation officielle : FastAPI (tutoriel complet), SQLAlchemy 2.0 (*Unified Tutorial*), Ultralytics, Roboflow *supervision*, LangGraph.
- Cours : *Practical Deep Learning for Coders* (fast.ai), CS231n de Stanford (vision), *Full Stack Deep Learning* (MLOps).
- Livres : *Designing Machine Learning Systems* (Chip Huyen), *Architecture Patterns with Python* (Percival & Gregory).

---

## 8. Décisions d'architecture (ADR)

Le détail de chaque décision est dans `docs/adr/`.

| ADR | Question | Décision |
| --- | --- | --- |
| 0001 | Monolithe modulaire ou microservices ? | Monolithe modulaire. |
| 0002 | Version de Python et outillage | Python 3.12 géré par uv. |
| 0003 | Où stocker les détections ? | Détections brutes en Parquet, événements en PostgreSQL. |
| 0004 | Licence du détecteur (Ultralytics AGPL ou RT-DETR Apache) | Ultralytics en R&D, réévaluation avant la première vente. |
| 0005 | LLM cloud ou local par défaut ? | Cloud en développement, local configurable ; décision client par client. |
| 0006 | Mode de manutention (unitaire ou palettes) | Les deux, plus un mode mixte, choisis par opération. |
| 0007 | Stockage objets | RustFS compatible S3 (MinIO n'est plus distribué en image Docker). |

---

## 9. Ajouts nécessaires au cahier des charges

- **Risque n°1 manquant** : accès à des vidéos réelles et à un site pilote. Réponse : convention de partenariat avec un entrepôt avant S1.
- **Section juridique** : déclaration auprès de l'autorité nationale de protection des données, information des salariés, durée de conservation, lieu d'hébergement.
- **Section terrain** : qualité et position des caméras (une caméra dédiée au quai sera probablement nécessaire), coupures, matériel serveur chez le client.
- **Modèle économique** : qui paie, combien, et quelle perte évitée justifie le prix.
