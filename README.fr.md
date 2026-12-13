# Agent Skills Toolkit

[Read in English](README.md)

Agent Skills Toolkit vise à développer des [Agent Skills](https://agentskills.io/)
réutilisables pour l’apprentissage, le génie logiciel et la gestion de projets.

Le projet étudie comment transformer des méthodes de travail récurrentes en
skills aux responsabilités claires, charger les ressources complémentaires au
besoin et évaluer leur comportement sur des assistants compatibles.

Le [guide d’installation](docs/installation/README.fr.md) présente la marche
à suivre et l’état de compatibilité pour chaque assistant.

## Catalogue des skills

| Catégorie | Skill | Usage | Évaluation |
| --- | --- | --- | --- |
| Études | [`exam-preparation`](skills/exam-preparation/SKILL.md) | Planifier les révisions et s’entraîner dans les conditions de l’examen. | [Examen avec feuille autorisée](evals/academic-workflows/README.fr.md#1-préparer-un-examen-avec-une-feuille-autorisée) |
| Études | [`academic-project`](skills/academic-project/SKILL.md) | Transformer un énoncé et un barème en jalons et critères d’acceptation. | [Plan de projet universitaire](evals/academic-workflows/README.fr.md#2-planifier-un-projet-universitaire) |
| Apprentissage | [`concept-explanation`](skills/concept-explanation/SKILL.md) | Comprendre comment un concept fonctionne, quand il s’applique et comment le réutiliser dans une autre situation. | [Coût amorti d’un ajout](evals/concept-explanation/README.fr.md) |
| Apprentissage | [`guided-exercise-solving`](skills/guided-exercise-solving/SKILL.md) | Recevoir un indice ciblé ou un retour sur une tentative, puis trouver soi-même la prochaine étape. | [Indices et retour sur une tentative](evals/guided-exercise-solving/README.fr.md) |
| Apprentissage | [`knowledge-management`](skills/knowledge-management/SKILL.md) | Organiser des supports de cours en notes réutilisables avec leurs sources et les questions à clarifier. | [Notes de cours contradictoires](evals/learning-workflows/README.fr.md#2-organiser-des-notes-de-cours-contradictoires) |
| Apprentissage | [`technology-learning`](skills/technology-learning/SKILL.md) | Planifier l’apprentissage pratique d’une technologie autour d’un objectif, avec des exercices et des critères de réussite. | [Parcours pratique](evals/learning-workflows/README.fr.md#1-planifier-un-apprentissage-pratique) |
| Génie logiciel | [`codebase-orientation`](skills/codebase-orientation/SKILL.md) | Cartographier une base de code inconnue, suivre une fonctionnalité et s’y retrouver ensuite. L’exploration se fait en lecture seule par défaut. | [Prise en main d’un dépôt](evals/codebase-orientation/README.fr.md) |
| Génie logiciel | [`debugging`](skills/debugging/SKILL.md) | Analyser un comportement inattendu, départager les hypothèses et vérifier une correction. | [Régression dans l’ordre des reçus](evals/debugging/README.fr.md) |
| Génie logiciel | [`code-review`](skills/code-review/SKILL.md) | Relire un diff en fonction du changement attendu et distinguer les régressions introduites des défauts préexistants. | [Relecture d’un diff](evals/code-review/README.fr.md) |
| Génie logiciel | [`testing-strategy`](skills/testing-strategy/SKILL.md) | Choisir les tests selon les risques et les comportements observables. | [Priorisation des tests](evals/software-quality/README.fr.md#1-prioriser-les-tests) |
| Génie logiciel | [`performance-optimization`](skills/performance-optimization/SKILL.md) | Mesurer une référence, chercher les goulots et comparer les changements à conditions équivalentes. | [Mesure des performances](evals/software-quality/README.fr.md#2-mesurer-un-problème-de-performance) |
| Génie logiciel | [`refactoring-modernization`](skills/refactoring-modernization/SKILL.md) | Faire évoluer le code par étapes réversibles qui préservent les contrats publics. | [Refactorisation ciblée](evals/software-quality/README.fr.md#3-planifier-une-refactorisation-ciblée) |
| Génie logiciel | [`requirements-engineering`](skills/requirements-engineering/SKILL.md) | Clarifier les besoins et écrire des critères d’acceptation observables. | [Clarification des exigences](evals/software-design/README.fr.md#1-clarifier-des-exigences) |
| Génie logiciel | [`software-architecture`](skills/software-architecture/SKILL.md) | Comparer des options de conception et vérifier la décision sur des scénarios représentatifs. | [Choix d’architecture](evals/software-design/README.fr.md#2-choisir-une-architecture) |
| Génie logiciel | [`technical-documentation`](skills/technical-documentation/SKILL.md) | Rédiger des guides fondés sur le comportement du projet et l’objectif du lecteur. | [Démarrage rapide](evals/software-design/README.fr.md#3-rédiger-un-démarrage-rapide-à-partir-des-preuves) |
| Génie logiciel | [`data-modeling`](skills/data-modeling/SKILL.md) | Déduire les entités, les relations et les contraintes à partir des règles métier. | [Historique des affectations](evals/data-workflows/README.fr.md#1-modéliser-lhistorique-des-affectations) |
| Génie logiciel | [`database-engineering`](skills/database-engineering/SKILL.md) | Faire évoluer une base en préservant l’intégrité et la compatibilité des données. | [Migration d’unicité](evals/data-workflows/README.fr.md#2-imposer-une-unicité-sur-des-données-existantes) |
| Génie logiciel | [`git-collaboration`](skills/git-collaboration/SKILL.md) | Organiser le travail sur les branches et préparer des commits cohérents. | — |
| Génie logiciel | [`security-audit`](skills/security-audit/SKILL.md) | Examiner les contrôles défensifs et planifier les corrections. | [Revue d’un contrôle d’accès](evals/final-workflows/README.fr.md#1-examiner-un-contrôle-daccès) |
| Génie logiciel | [`ux-ui-design`](skills/ux-ui-design/SKILL.md) | Concevoir des parcours et vérifier leur accessibilité et leurs états d’interaction. | — |
| Systèmes et infrastructures | [`system-configuration`](skills/system-configuration/SKILL.md) | Modifier une configuration avec un plan de vérification et de retour arrière. | [Configuration locale](evals/infrastructure-workflows/README.fr.md#1-modifier-une-configuration-locale) |
| Systèmes et infrastructures | [`home-lab`](skills/home-lab/SKILL.md) | Planifier les services locaux, les sauvegardes indépendantes et les essais de restauration. | [Restauration d’un labo personnel](evals/infrastructure-workflows/README.fr.md#2-préparer-la-restauration-dun-labo-personnel) |
| Systèmes et infrastructures | [`devops-deployment`](skills/devops-deployment/SKILL.md) | Organiser un déploiement avec des contrôles de compatibilité et un plan de retour arrière. | [Déploiement progressif](evals/infrastructure-workflows/README.fr.md#3-planifier-un-déploiement-progressif) |
| Innovation et gestion de projets | [`presentation-preparation`](skills/presentation-preparation/SKILL.md) | Préparer et répéter un exposé ou une démo en fonction du public et du temps disponible. | [Courte démonstration orale](evals/academic-workflows/README.fr.md#3-préparer-une-courte-démonstration-orale) |
| Innovation et gestion de projets | [`idea-validation`](skills/idea-validation/SKILL.md) | Examiner les premières preuves et choisir quelle hypothèse vérifier en priorité. | [Validation d’une idée](evals/innovation-workflows/README.fr.md#1-valider-une-idée) |
| Innovation et gestion de projets | [`product-prototyping`](skills/product-prototyping/SKILL.md) | Cadrer un prototype autour d’une hypothèse et définir comment interpréter l’essai. | [Cadrage d’un prototype](evals/innovation-workflows/README.fr.md#2-cadrer-un-prototype) |
| Innovation et gestion de projets | [`project-management`](skills/project-management/SKILL.md) | Planifier une livraison à partir des jalons, des responsabilités, des dépendances et des risques. | [Planification de la livraison](evals/innovation-workflows/README.fr.md#3-planifier-la-livraison) |
| Carrière | [`job-application`](skills/job-application/SKILL.md) | Analyser une offre et adapter une candidature à partir d’expériences vérifiables. | [Adaptation d’une candidature](evals/career-workflows/README.fr.md#1-adapter-une-candidature) |
| Carrière | [`technical-interview`](skills/technical-interview/SKILL.md) | S’entraîner aux questions techniques, en accompagnement ou en simulation. | [Entretien simulé](evals/career-workflows/README.fr.md#2-amorcer-un-entretien-simulé) |
| Carrière | [`career-planning`](skills/career-planning/SKILL.md) | Prioriser les compétences à acquérir et planifier des jalons qui démontrent la progression. | [Progression professionnelle](evals/career-workflows/README.fr.md#3-planifier-sa-progression-professionnelle) |
| Recherche et prise de décision | [`research-verification`](skills/research-verification/SKILL.md) | Vérifier des affirmations et comparer des preuves divergentes. | [Vérification d’une affirmation](evals/research-and-decisions/README.fr.md#1-vérifier-une-affirmation-avec-des-sources-divergentes) |
| Recherche et prise de décision | [`decision-support`](skills/decision-support/SKILL.md) | Comparer les options et préciser quand la recommandation change. | [Comparaison de méthodes](evals/research-and-decisions/README.fr.md#2-comparer-deux-méthodes-de-compilation) |
| Intelligence artificielle | [`prompt-engineering`](skills/prompt-engineering/SKILL.md) | Clarifier les consignes et tester les modifications de prompts. | [Comparaison du prompt et du contexte](evals/final-workflows/README.fr.md#2-distinguer-le-prompt-du-contexte) |
| Intelligence artificielle | [`context-engineering`](skills/context-engineering/SKILL.md) | Sélectionner et organiser les preuves transmises à l’assistant. | [Comparaison du prompt et du contexte](evals/final-workflows/README.fr.md#2-distinguer-le-prompt-du-contexte) |
| Intelligence artificielle | [`agent-engineering`](skills/agent-engineering/SKILL.md) | Concevoir des workflows d’outils avec des validations et des règles de reprise. | [Validation humaine d’un outil](evals/final-workflows/README.fr.md#3-soumettre-un-outil-à-une-validation-humaine) |
| Intelligence artificielle | [`ai-evaluation`](skills/ai-evaluation/SKILL.md) | Comparer les réponses d’un modèle avec des scénarios et critères reproductibles. | — |
| Intelligence artificielle | [`local-inference`](skills/local-inference/SKILL.md) | Évaluer la compatibilité, la mémoire, la confidentialité et les performances en local. | — |
| Intelligence artificielle | [`skill-engineering`](skills/skill-engineering/SKILL.md) | Concevoir des skills et vérifier leur découverte et leur comportement. | — |
| Finance | [`personal-finance`](skills/personal-finance/SKILL.md) | Organiser un budget et comparer des scénarios de trésorerie à court terme. | [Budget et planification](evals/final-workflows/README.fr.md#4-passer-du-budget-aux-hypothèses-à-long-terme) |
| Finance | [`wealth-planning`](skills/wealth-planning/SKILL.md) | Comparer des scénarios à long terme et identifier les hypothèses à vérifier. | [Budget et planification](evals/final-workflows/README.fr.md#4-passer-du-budget-aux-hypothèses-à-long-terme) |
| Organisation personnelle | [`personal-organization`](skills/personal-organization/SKILL.md) | Prioriser ses engagements et construire un plan adapté au temps disponible. | — |

Chaque guide d’évaluation propose des scénarios en français et en anglais
qu’on peut rejouer dans Codex CLI.

La [feuille de route](docs/roadmap/README.fr.md) présente les pilotes et les
autres pistes à l’étude.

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

## Licence

Le Toolkit est disponible sous [licence MIT](LICENSE).
