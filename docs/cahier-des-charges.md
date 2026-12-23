# Soacha : Cahier des charges fonctionnel et technique

Dec 1, 2026 · @TechNum

**Soacha : L'audit intelligent des opérations physiques par l'IA.**

| Élément | Valeur |
| --- | --- |
| Document | Cahier des charges fonctionnel et technique |
| Version | 1.0, décembre 2026 |
| Statut | Projet retenu |
| Porteur | ZSR-TechNum |
| Mots-clés | IA agentique · Computer Vision · Deep Learning · OCR · RAG · Local-first |
| Premier jalon | V0.1 COGNITRA moteur de vision (détection, suivi, comptage de cartons) |

## 1. Présentation générale

Soacha est une plateforme qui surveille, analyse et audite les opérations physiques des entreprises en croisant leurs vidéos, leurs documents et leurs données de gestion.

**Problème central.** Les entreprises disposent souvent de caméras, de documents commerciaux et de logiciels de gestion, mais ces sources restent séparées. Soacha les rapproche pour détecter les incohérences et fournir des éléments vérifiables.

La plateforme combine six briques :

| Brique | Rôle |
| --- | --- |
| Vision par ordinateur | Interpréter les flux vidéo |
| Deep Learning | Détecter, classifier et suivre les objets |
| OCR | Exploiter les documents et les étiquettes |
| RAG | Interroger les documents de l'entreprise |
| IA agentique | Enquêter sur les anomalies et coordonner les actions |
| Analyse temporelle | Reconstruire la chronologie des événements |

## 2. Objectifs du produit

Le produit couvre huit fonctions, de l'observation brute jusqu'au rapport d'audit.

| Objectif | Fonction attendue |
| --- | --- |
| Observer | Analyser les vidéos des opérations |
| Identifier | Reconnaître les objets et marchandises |
| Quantifier | Compter les unités et les mouvements |
| Vérifier | Comparer les observations aux documents |
| Enquêter | Rechercher l'origine des anomalies |
| Expliquer | Justifier les résultats par des preuves |
| Alerter | Informer les responsables |
| Documenter | Produire des rapports d'audit |

## 3. Utilisateurs cibles

Six profils utilisent la plateforme ; leurs droits sont contrôlés par organisation, par rôle et par périmètre opérationnel (entrepôt, caméra, type d'opération).

| Profil | Usage principal |
| --- | --- |
| Administrateur de la plateforme | Configuration, organisations, comptes et rôles |
| Directeur d'entreprise | Tableaux de bord, rapports d'audit |
| Responsable logistique | Suivi des réceptions et expéditions, écarts |
| Responsable d'entrepôt | Caméras, zones, validation des quantités |
| Auditeur interne | Investigations, preuves, rapports |
| Agent opérationnel | Import de vidéos et documents, confirmation physique |

## 4. Périmètre fonctionnel du MVP

Le MVP couvre un seul scénario : la réception et l'expédition de marchandises dans un entrepôt. La surveillance de l'entreprise entière est hors périmètre.

### Module A : Gestion des vidéos

- Import de vidéos MP4 et AVI.
- Enregistrement de la date, de la durée et de la caméra source.
- Association de chaque vidéo à une opération : réception ou expédition.
- Découpage automatique en séquences.
- Extraction d'images à intervalle configurable.
- Consultation des séquences liées à une anomalie.

### Module B : Vision par ordinateur

| Fonction | Technologie envisagée | Priorité |
| --- | --- | --- |
| Détection des cartons, palettes et véhicules | YOLO | MVP |
| Suivi d'un objet dans la vidéo | ByteTrack | MVP |
| Comptage des passages | OpenCV (lignes virtuelles) | MVP |
| Détection des zones d'intérêt | OpenCV | MVP |
| Lecture des étiquettes | OCR | Ultérieure |
| Classification des catégories de marchandises | CNN ou YOLO spécialisé | Ultérieure |
| Analyse des anomalies visuelles | Modèles de détection d'anomalies | Ultérieure |

Pour chaque détection, le système conserve : coordonnées, classe, identifiant de suivi, score de confiance et horodatage.

**Limite assumée.** Le comptage se fait d'abord sur des passages franchissant des lignes virtuelles. Le comptage de cartons empilés ou partiellement masqués est reporté à une phase ultérieure.

### Module C : Gestion documentaire

| Format | Contenu typique |
| --- | --- |
| PDF | Factures, bons de commande, bons de livraison |
| Images | Photos de documents et d'étiquettes |
| Excel / CSV | Listes de marchandises |
| DOCX | Documents commerciaux |

Champs extraits : numéro de document, fournisseur, destinataire, date de l'opération, référence produit, quantité prévue, quantité déclarée, observations.

Une interface de correction permet de valider ou rectifier les champs lorsque la confiance OCR est faible.

### Module D : Rapprochement intelligent

Le module compare trois quantités et ne les confond jamais :

| Quantité | Source |
| --- | --- |
| Déclarée | Documents (bon de livraison, facture) |
| Estimée | Analyse vidéo |
| Confirmée | Contrôle physique par un opérateur |

**Exemple.** Réception : le bon de livraison déclare 120 cartons, l'analyse vidéo compte 114 passages. L'écart apparent de 6 cartons ouvre une investigation. Le système vérifie les passages, les occultations, les erreurs de suivi et les autres séquences avant de conclure.

Un écart entre quantité déclarée et quantité estimée est une anomalie à examiner, jamais une preuve de vol ou de perte.

### Module E : Visual Investigation Engine

C'est le module qui donne son identité au produit : un responsable pose une question en langage naturel et obtient une réponse étayée.

Exemples de questions :

- « Pourquoi la réception de mardi présente-t-elle un écart ? »
- « Quels mouvements ont eu lieu après la fermeture ? »
- « Montre-moi les marchandises qui n'ont pas été associées à un document. »
- « Compare les réceptions de cette semaine. »

Chaque réponse contient :

1. Une explication compréhensible.
2. Les événements concernés.
3. Les documents utilisés.
4. Les séquences vidéo correspondantes.
5. Les niveaux de confiance.
6. Les limites de l'analyse.
7. Une recommandation d'action.

**Règle absolue :** le système n'invente jamais une séquence vidéo, une quantité ou une preuve.

## 5. Architecture agentique

Un agent central (Supervisor) planifie et coordonne des agents spécialisés ; seuls trois agents font appel à un LLM.

&#91;embedded content: Architecture agentique · 1 superviseur, 6 agents spécialisés, 1 agent de restitution\]

Les calculs, le comptage, les comparaisons et les contrôles sont faits par du code Python déterministe. Les LLM servent à planifier, interpréter les demandes et synthétiser les résultats.

| Agent | Entrées | Sorties | Moteur |
| --- | --- | --- | --- |
| Supervisor | Question ou événement | Plan d'exécution | LLM |
| Vision | Vidéos et images | Détections | YOLO (ML) |
| Tracking | Détections successives | Trajectoires | ByteTrack (déterministe) |
| Document | Documents | Données structurées | OCR + règles |
| Reconciliation | Quantités et événements | Écarts | Python déterministe |
| Investigation | Écarts et historique | Hypothèses argumentées | LLM + outils |
| Verification | Hypothèses et preuves | Résultats vérifiés ou incertains | Python déterministe |
| Reporting | Résultats validés | Rapport d'audit | LLM (synthèse) |

## 6. Architecture technique

Le socle est entièrement Python, open source et exécutable en local (local-first). Ces choix sont initiaux, pas définitifs.

| Couche | Technologie retenue |
| --- | --- |
| Langage principal | Python |
| Computer Vision | OpenCV |
| Deep Learning | PyTorch |
| Détection | Ultralytics YOLO |
| Tracking | ByteTrack |
| OCR | PaddleOCR |
| Orchestration des agents | LangGraph |
| API | FastAPI |
| LLM local | Ollama |
| Base relationnelle | PostgreSQL |
| Recherche vectorielle | pgvector |
| Stockage vidéo | Stockage compatible S3 (RustFS) ou local |
| Frontend | Next.js |
| Conteneurisation | Docker Compose |
| Tests | Pytest |

**Licences.** Les licences des modèles et bibliothèques doivent être vérifiées avant toute exploitation commerciale (Ultralytics YOLO est notamment publié sous AGPL-3.0, avec licence entreprise payante).

### Schéma logique

&#91;embedded content: Schéma logique · 2 flux d'entrée, 1 moteur de rapprochement, 5 étapes d'investigation et de restitution\]

Les deux flux d'entrée restent séparés jusqu'au moteur de rapprochement ; tout ce qui suit travaille sur des écarts, pas sur la vidéo brute.

## 7. Modèle de données

Dix-sept entités, regroupées en quatre domaines. Chaque enregistrement est rattaché à son organisation et à son opération ; l'isolation des données entre entreprises est obligatoire.

| Domaine | Entité | Rôle |
| --- | --- | --- |
| Accès | Organization | Entreprise cliente |
| Accès | User | Utilisateur |
| Accès | Role | Permissions |
| Terrain | Warehouse | Entrepôt |
| Terrain | Camera | Source vidéo |
| Terrain | Video | Vidéo importée |
| Terrain | Operation | Réception ou expédition |
| Terrain | Product | Référence de marchandise |
| Terrain | Document | Document commercial |
| Vision | Detection | Objet détecté (boîte, classe, confiance, horodatage) |
| Vision | Track | Suivi d'un objet dans le temps |
| Vision | Event | Mouvement observé (ex. passage de ligne) |
| Audit | Discrepancy | Écart constaté |
| Audit | Investigation | Dossier d'investigation |
| Audit | Evidence | Preuve associée (séquence, document, mesure) |
| Audit | AgentExecution | Trace d'exécution d'un agent |
| Audit | AuditReport | Rapport produit |

## 8. Sécurité et fiabilité

La plateforme manipule des vidéos de salariés, des informations commerciales et des documents confidentiels ; la sécurité fait partie du MVP, pas d'une phase ultérieure.

| Exigence | Portée |
| --- | --- |
| Authentification et gestion des rôles | Tous les utilisateurs |
| Isolation stricte des organisations | Toutes les données |
| Chiffrement | Communications et données sensibles |
| Journalisation | Accès et actions des agents |
| Conservation configurable | Vidéos |
| Masquage des visages | Optionnel, par organisation |
| Contrôle d'accès | Preuves |
| Validation humaine | Avant toute action sensible |
| Protection contre l'injection d'instructions | Contenu des documents analysés |

**Règle de conception.** Soacha signale des anomalies opérationnelles. Il n'attribue jamais automatiquement une faute ou une intention à une personne, et ne déclenche aucune sanction contre un employé.

## 9. Plan de développement

Le développement est progressif, sur environ 12 semaines, à ajuster selon le matériel disponible et les résultats des premiers tests.

&#91;embedded content: Plan de développement · 9 phases sur 12 semaines\]

Les phases sont séquentielles : chacune s'appuie sur le livrable de la précédente.

| Phase | Livrable |
| --- | --- |
| 1. Environnement | Projet Python, Docker, API |
| 2. Vision | Détection et comptage vidéo |
| 3. Tracking | Suivi des marchandises |
| 4. Documents | OCR et extraction |
| 5. Rapprochement | Comparaison vidéo / documents |
| 6. Agents IA | Orchestration LangGraph |
| 7. Investigation | Recherche et vérification des preuves |
| 8. Dashboard | Interface et rapports |
| 9. Validation | Tests, mesures et corrections |

## 10. Dimension scientifique et recherche

Le projet vise aussi une contribution scientifique, démontrée par comparaison expérimentale avec des méthodes existantes.

**Axe de recherche proposé.** « Système multimodal agentique pour l'audit intelligent et la détection d'anomalies dans les opérations logistiques par fusion de données visuelles et documentaires. »

### Questions de recherche

1. Comment fusionner efficacement les observations vidéo et les informations documentaires ?
2. Comment réduire les erreurs de comptage liées aux occultations et aux mouvements ?
3. Comment faire collaborer plusieurs agents spécialisés pour enquêter sur une anomalie ?
4. Comment mesurer la fiabilité des explications produites par les agents ?
5. Comment concevoir une architecture multimodale performante sur du matériel local aux ressources limitées ?

### Indicateurs

| Domaine | Métrique |
| --- | --- |
| Détection | mAP50, mAP50-95 |
| Tracking | IDF1, HOTA |
| Comptage | MAE, RMSE |
| OCR | Character Error Rate (CER) |
| RAG | Recall@K, MRR |
| Agents | Taux de réussite des tâches |
| Fiabilité | Taux de conclusions correctement justifiées |
| Performance | Latence, mémoire, utilisation GPU |

**Point de vigilance.** La combinaison de technologies existantes ne suffit pas, à elle seule, à établir une contribution scientifique originale.

## 11. Critères d'acceptation du MVP

Le premier prototype est fonctionnel lorsqu'il réussit les dix tests suivants.

- [ ] Importer une vidéo d'entrepôt.
- [ ] Détecter et suivre les cartons dans une zone définie.
- [ ] Compter les passages sur une ligne virtuelle.
- [ ] Importer un bon de livraison.
- [ ] Extraire les quantités déclarées.
- [ ] Comparer les observations visuelles aux données documentaires.
- [ ] Identifier les écarts potentiels.
- [ ] Lancer une investigation agentique.
- [ ] Afficher les séquences vidéo et les documents justificatifs.
- [ ] Générer un rapport d'audit.

Les seuils de précision seront fixés après constitution d'un jeu de données de référence annoté, plutôt que d'annoncer arbitrairement 99 %.

## 12. Organisation du dépôt GitHub

Un monorepo, un dossier par brique fonctionnelle ; chaque agent a son propre dossier.

```
soacha/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   └── requirements.txt
├── computer_vision/
│   ├── detection/
│   ├── tracking/
│   ├── counting/
│   ├── anomaly_detection/
│   └── preprocessing/
├── document_ai/
│   ├── ocr/
│   ├── extraction/
│   └── validation/
├── agents/
│   ├── supervisor/
│   ├── vision_agent/
│   ├── document_agent/
│   ├── reconciliation_agent/
│   ├── investigation_agent/
│   ├── verification_agent/
│   └── reporting_agent/
├── reconciliation/
├── frontend/
├── storage/
├── tests/
├── datasets/
├── docs/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

**À aligner.** L'architecture (section 5) prévoit un Tracking Agent, absent de `agents/` : soit ajouter `agents/tracking_agent/`, soit décider que le Vision Agent couvre détection et suivi.

## 13. Risques à anticiper

Sept risques identifiés, chacun avec une réponse prévue dès la conception.

| Risque | Réponse prévue |
| --- | --- |
| Cartons masqués | Plusieurs angles de caméra et suivi temporel |
| Comptage erroné | Calibration, règles de passage et validation |
| Mauvais OCR | Contrôle de confiance et correction humaine |
| Faux positifs | Agent de vérification et preuves |
| Ressources matérielles limitées | Modèles légers et traitement par lots |
| Vidéos volumineuses | Stockage et indexation des séquences |
| Erreurs des agents | Outils déterministes et journalisation |

## 14. Démarrage du développement

**Décision : le développement commence par le moteur de vision, pas par les agents IA.**

Si le système ne sait pas détecter, suivre et compter correctement les marchandises, les agents ne feront que raisonner sur des données erronées.

**Objectif Soacha V0.1 :** un moteur de vision qui analyse une vidéo d'entrepôt, détecte les cartons, suit leurs déplacements et compte les passages sur une ligne virtuelle.

| Élément V0.1 | Contenu |
| --- | --- |
| Entrée | Une vidéo MP4 ou AVI d'une réception |
| Traitement | YOLO (détection), puis ByteTrack (suivi), puis ligne virtuelle OpenCV (comptage) |
| Sortie | Nombre de passages + détections horodatées (coordonnées, classe, ID de suivi, confiance) |
| Mesure | MAE du comptage, IDF1 du suivi, sur un jeu annoté de référence |
| Échéance | Fin de la semaine 4 (phases 1 à 3) |
