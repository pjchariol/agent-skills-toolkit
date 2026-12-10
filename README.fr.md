# Agent Skills Toolkit

[Read in English](README.md)

Agent Skills Toolkit vise à développer des [Agent Skills](https://agentskills.io/)
réutilisables pour l’apprentissage, le génie logiciel et la gestion de projets.

Le projet étudie comment transformer des méthodes de travail récurrentes en
skills aux responsabilités claires, charger les ressources complémentaires au
besoin et évaluer leur comportement sur des assistants compatibles.

Le [guide d’installation](docs/installation/README.fr.md) présente la marche
à suivre et l’état de compatibilité pour chaque assistant.

## Pilotes actuels

[Codebase Orientation](skills/codebase-orientation/SKILL.md) aide à comprendre
une base de code inconnue. La skill présente les composants pertinents, suit
un flux représentatif dans le code et fournit un guide pour s’y retrouver.
L’exploration se fait en lecture seule par défaut.

Le [guide d’évaluation](evals/codebase-orientation/README.fr.md) explique comment
essayer le pilote avec Codex CLI. Il comprend un projet fictif et des scénarios
sur la sélection automatique en français et en anglais, la modification seule
et la prise en main avant un changement prévu.

[Debugging](skills/debugging/SKILL.md) aide à analyser un comportement
inattendu, à départager des hypothèses et à vérifier une correction proposée.
Son [guide d’évaluation](evals/debugging/README.fr.md) utilise une régression
dans l’ordre de traitement pour tester le diagnostic en français et en anglais
et vérifier la sélection entre les deux skills.

[Code Review](skills/code-review/SKILL.md) évalue un diff à partir du changement
attendu et présente des constats exploitables. Son
[guide d’évaluation](evals/code-review/README.fr.md) vérifie si la relecture
distingue une régression introduite d’un problème préexistant.

L’[évaluation de la combinaison des skills](evals/skill-composition/README.fr.md)
examine leur sélection lorsqu’une demande réunit plusieurs tâches.

Les exemples et les scénarios de test publics utilisent des données fictives
ou anonymisées. Conservez les prompts d’origine, les paramètres personnels et
les transcriptions brutes des évaluations hors du dépôt.

## Exécuter les vérifications localement

Depuis la racine du dépôt, crée un environnement virtuel avec Python 3.11
ou une version ultérieure, puis installe les dépendances des vérifications.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements-checks.txt
```

Lance les mêmes vérifications que GitHub Actions avant de faire un commit.

```sh
.venv/bin/python -B scripts/check.py
```

La commande valide les métadonnées des skills, les cibles des liens Markdown
locaux et les liens entre les README bilingues. Elle exécute aussi les tests
unitaires du projet fictif. Le guide d’évaluation décrit les essais de
comportement dans Codex.
