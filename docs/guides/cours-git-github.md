# Cours : Git, GitHub et les branches

Ce guide explique pourquoi et comment on travaille avec Git et GitHub dans le projet Soacha. Il part de zéro et va jusqu'au cycle complet utilisé en entreprise.

---

## 1. À quoi servent Git et GitHub

**Git** est un logiciel installé sur votre machine. Il enregistre l'historique de votre projet : chaque version, qui l'a faite, quand et pourquoi. Il permet de revenir en arrière à tout moment.

**GitHub** est un site web qui héberge une copie de votre dépôt Git. Il sert à :

- **sauvegarder** le projet ailleurs que sur votre disque ;
- **collaborer** : plusieurs personnes travaillent sur le même projet ;
- **relire** le code avant de l'accepter (les Pull Requests) ;
- **vérifier automatiquement** le code à chaque envoi (GitHub Actions, notre CI).

Git fonctionne sans GitHub. GitHub ne fonctionne pas sans Git.

---

## 2. Le vocabulaire de base

| Mot | Signification | Dans Soacha |
| --- | --- | --- |
| **Dépôt** (*repository*) | Le dossier du projet suivi par Git | `D:\Bureau\Project\Trace AI` |
| **Commit** | Une photo du projet à un instant donné, avec un message | `a5ccf61 chore: initialiser le projet Soacha` |
| **Branche** | Une ligne de travail indépendante | `main`, `chore/maj-actions-ci` |
| **`main`** | La branche principale, toujours fonctionnelle | |
| **`HEAD`** | La branche sur laquelle vous êtes en ce moment | |
| **Distant** (*remote*) | La copie du dépôt sur GitHub, appelée `origin` | `github.com/SotissiRZ/Soacha-AI` |
| **Pull Request (PR)** | Une demande pour fusionner une branche dans `main` | PR n°1 |

Il existe donc **deux copies** du dépôt : la vôtre (locale) et celle de GitHub (distante). Elles ne se synchronisent jamais toutes seules :

- `git push` envoie vos commits vers GitHub ;
- `git pull` récupère les commits de GitHub chez vous.

---

## 3. Les trois zones d'un fichier

C'est la notion qui vous a bloqué au premier commit de la PR n°1. Un changement passe par trois zones :

```
  1. Répertoire de travail        2. Zone de préparation         3. Historique
     (vos fichiers sur disque)       (staging)                      (les commits)

     vous modifiez un fichier  --git add-->  prêt à partir  --git commit-->  enregistré
```

- **Modifié** : le fichier a changé sur votre disque, Git le voit mais ne l'enregistre pas.
- **Préparé** : vous avez dit « ce changement fera partie du prochain commit » avec `git add`.
- **Commité** : le changement est enregistré pour toujours dans l'historique.

Pourquoi cette étape intermédiaire ? Pour choisir précisément ce qui part dans un commit. Si vous avez modifié 5 fichiers pour deux raisons différentes, vous faites deux commits propres au lieu d'un seul fourre-tout.

`git status` vous montre à tout moment où en est chaque fichier : en rouge, modifié mais pas préparé ; en vert, préparé.

---

## 4. Pourquoi des branches

### Le problème sans branche

Imaginez que vous travaillez directement sur `main`. Vous commencez le pipeline vision, c'est à moitié fait, rien ne marche encore. À ce moment :

- `main` est cassée : impossible de faire une démonstration ou de corriger un bug urgent ;
- personne ne peut relire votre travail avant qu'il soit mélangé au reste ;
- si l'idée était mauvaise, il faut défaire les changements un par un.

### La solution : une branche par tâche

Une branche est une **copie de travail parallèle**. Vous y faites ce que vous voulez sans toucher à `main`. Quand c'est terminé, testé et relu, vous la fusionnez.

```
main         o-----------o----------------------o   (toujours fonctionnelle)
              \                                /
feat/vision    o----o----o----o----o----------o    (votre travail en cours)
               début   commits de travail    fusion par PR
```

**Les règles du projet :**

1. `main` est **toujours fonctionnelle**. On n'y commite jamais directement.
2. **Une branche = une tâche** (une fonctionnalité, une correction).
3. Une branche **vit peu de temps** : quelques jours au plus. Plus elle vit longtemps, plus elle s'éloigne de `main` et plus la fusion devient difficile.
4. On fusionne **par Pull Request**, après passage de la CI au vert.

C'est ce qu'on appelle le *trunk-based development* (développement sur le tronc), utilisé par la plupart des équipes modernes.

---

## 5. Nommer ses branches et ses commits

### Les branches : `type/description-courte`

| Type | Usage | Exemple |
| --- | --- | --- |
| `feat/` | Nouvelle fonctionnalité | `feat/pipeline-vision` |
| `fix/` | Correction de bug | `fix/comptage-double` |
| `docs/` | Documentation seule | `docs/cours-git` |
| `chore/` | Maintenance, outillage | `chore/maj-actions-ci` |
| `test/` | Ajout de tests seuls | `test/franchissement-ligne` |

En minuscules, avec des tirets, sans accents ni espaces.

### Les commits : Conventional Commits

```
type: description à l'infinitif, en minuscules
```

Exemples :

```
feat: ajouter la détection des sacs
fix: ne plus compter les retours à vide
docs: ajouter les comptages de référence
test: couvrir le franchissement de ligne dans les deux sens
```

Un bon message répond à la question : « Si j'applique ce commit, il va... » ajouter la détection des sacs.

---

## 6. Le cycle complet, pas à pas

C'est le cycle à suivre pour **chaque tâche**. Les commandes sont écrites pour le terminal `cmd` de Windows.

### Étape 1 : partir d'une `main` à jour

```
git switch main
git pull
```

- `git switch main` : se placer sur la branche `main`.
- `git pull` : récupérer ce qui a été fusionné sur GitHub depuis la dernière fois.

On part toujours de la version la plus récente, sinon on travaille sur une base périmée.

### Étape 2 : créer la branche

```
git switch -c feat/pipeline-vision
```

- `-c` signifie *create* : créer la branche **et** s'y placer.
- La nouvelle branche part de l'endroit où vous êtes (ici `main` à jour).
- Les fichiers modifiés et non commités vous **suivent** sur la nouvelle branche : rien n'est perdu.

Vérification :

```
git branch
```

L'étoile `*` indique la branche active.

*Remarque : vous verrez aussi `git checkout -b feat/...` dans les tutoriels. C'est l'ancienne commande, elle fait la même chose. `git switch` est plus récente et plus claire.*

### Étape 3 : travailler et commiter

Vous modifiez des fichiers, puis :

```
git status
git add data/sources.md docs/adr/0006-modes-de-manutention.md
git commit -m "docs: ajouter les comptages de référence"
```

- **Commitez souvent**, à chaque petite étape qui fonctionne. Un commit = un changement cohérent.
- Les hooks pre-commit s'exécutent à chaque commit. S'ils corrigent un fichier, refaites `git add` puis le même `git commit`.

Pour voir ce que vous allez commiter avant de le faire :

```
git diff            (changements pas encore préparés)
git diff --staged   (changements préparés, qui partiront au commit)
```

### Étape 4 : envoyer la branche sur GitHub

```
git push -u origin HEAD
```

- `origin` : le dépôt GitHub.
- `HEAD` : la branche sur laquelle vous êtes. Impossible de se tromper de branche.
- `-u` : relie votre branche locale à celle de GitHub. Ensuite, un simple `git push` suffit.

Vous pouvez pousser plusieurs fois pendant le travail : c'est aussi une sauvegarde.

### Étape 5 : ouvrir la Pull Request

Sur GitHub, un bandeau jaune propose « Compare & pull request ». Cliquez dessus et remplissez :

- **Titre** : comme un message de commit (`feat: pipeline de détection et comptage`).
- **Description** : ce que fait la PR, pourquoi, comment la tester. Une bonne description fait gagner du temps à celui qui relit, y compris à vous dans six mois.

Ensuite :

1. **La CI se lance** automatiquement. Attendez qu'elle soit verte.
2. **La relecture** : relisez vous-même l'onglet « Files changed », ou demandez-moi de relire.
3. **Si quelque chose ne va pas** : corrigez sur la même branche, commitez, poussez. La PR se met à jour toute seule.

### Étape 6 : fusionner

Bouton « Merge pull request ». GitHub propose trois options :

| Option | Effet | Quand l'utiliser |
| --- | --- | --- |
| **Create a merge commit** | Garde tous les commits de la branche + un commit de fusion | Par défaut (c'est ce que vous avez fait pour la PR n°1) |
| **Squash and merge** | Regroupe tous les commits de la branche en un seul sur `main` | **Recommandé** : `main` garde un historique lisible, une ligne par fonctionnalité |
| **Rebase and merge** | Recopie les commits un par un sur `main`, sans commit de fusion | Pour équipes expérimentées |

Après la fusion, cliquez sur **« Delete branch »** pour supprimer la branche sur GitHub.

### Étape 7 : faire le ménage en local

```
git switch main
git pull
git branch -d feat/pipeline-vision
git fetch --prune
```

- `git branch -d` : supprime la branche locale. Git refuse si elle n'a pas été fusionnée : c'est une sécurité.
- `git fetch --prune` : oublie les branches supprimées sur GitHub.

Et on recommence à l'étape 1 pour la tâche suivante.

---

## 7. Voir ce qui se passe

| Commande | Ce qu'elle montre |
| --- | --- |
| `git status` | Branche active, fichiers modifiés, préparés, non suivis |
| `git log --oneline --graph --all` | L'historique sous forme d'arbre, toutes branches confondues |
| `git branch -a` | Toutes les branches, locales et distantes |
| `git diff` | Le détail des lignes modifiées |

Dans VS Code, l'icône « Source Control » (Ctrl+Shift+G) montre la même chose de façon graphique. C'est pratique, mais connaître les commandes vous permet de comprendre ce que fait l'interface.

---

## 8. Les erreurs fréquentes et leurs solutions

| Situation | Message ou symptôme | Solution |
| --- | --- | --- |
| Commit avec des apostrophes dans `cmd` | `pathspec 'mettre' did not match` | Toujours des guillemets doubles : `git commit -m "..."` |
| Oubli de `git add` | `no changes added to commit` | `git add <fichier>` puis recommencer le commit |
| Push de la mauvaise branche | `Everything up-to-date` alors que vous avez commité | `git push -u origin HEAD` |
| Commit fait sur `main` par erreur, pas encore poussé | `git status` indique `ahead of 'origin/main' by 1 commit` | `git switch -c feat/ma-tache` (le commit part avec la nouvelle branche), puis `git switch main` et `git reset --hard origin/main` pour remettre `main` à l'état de GitHub. **Attention**, `reset --hard` efface les changements non commités : vérifiez `git status` avant |
| La branche a pris du retard sur `main` | La PR indique « This branch is out-of-date » | `git switch main`, `git pull`, `git switch feat/ma-tache`, `git merge main` |
| Conflit lors d'une fusion | `CONFLICT (content): Merge conflict in ...` | Ouvrir le fichier, choisir entre les blocs `<<<<<<<` et `>>>>>>>` (VS Code propose des boutons), puis `git add` et `git commit` |
| Un hook bloque le commit | `Failed` dans la liste des hooks | Lire le message du hook, corriger, `git add`, recommencer |

**Règle d'or** : en cas de doute, ne tapez pas de commande au hasard. Faites `git status`, lisez le message (Git suggère souvent la bonne commande), ou demandez.

---

## 9. Protéger `main` sur GitHub (recommandé)

Pour rendre la règle « jamais de commit direct sur `main` » obligatoire, même pour vous :

GitHub, **Settings**, **Branches** (ou **Rules**, **Rulesets**), **Add rule** pour `main` :

- **Require a pull request before merging** : interdit le push direct sur `main` ;
- **Require status checks to pass** : choisir le job `backend` de la CI. Impossible de fusionner si la CI est rouge.

C'est ce que font toutes les équipes professionnelles : la discipline est garantie par l'outil, pas par la mémoire.

---

## 10. Aide-mémoire

```
# Début de tâche
git switch main
git pull
git switch -c type/description

# Pendant la tâche (à répéter)
git status
git add <fichiers>
git commit -m "type: description"
git push -u origin HEAD        (la première fois, ensuite : git push)

# Sur GitHub
Ouvrir la PR, attendre la CI verte, relire, Squash and merge, Delete branch

# Fin de tâche
git switch main
git pull
git branch -d type/description
git fetch --prune
```
