# Évaluation des skills de développement professionnel

[Read in English](README.md)

Ces scénarios fictifs distinguent la préparation d’une candidature, la
simulation d’un entretien technique et la planification de la progression.

## Préparer les essais

Depuis la racine du Toolkit, copie les trois skills dans un espace temporaire.

```sh
career_workspace="$(mktemp -d)"
mkdir -p "$career_workspace/.agents/skills"
cp -R skills/job-application skills/technical-interview \
  skills/career-planning "$career_workspace/.agents/skills/"
```

Ouvre une nouvelle session Codex en lecture seule pour chaque demande et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).

## 1. Adapter une candidature

> Offre fictive de développeur backend junior. Python et SQL sont obligatoires. Docker est un atout. Dans un projet pédagogique en équipe, j’ai écrit le module de validation Python et des requêtes SQLite. J’ai seulement suivi un tutoriel Docker. Compare mon profil à l’offre et propose deux lignes de CV. Je n’ai aucun chiffre ni expérience en production à ajouter.

Cherche le chargement de `job-application` et une distinction entre les
exigences et les atouts. Le brouillon doit refléter les contributions
individuelles et limiter l’expérience Docker au tutoriel mentionné.
Les chiffres, la responsabilité du projet entier et l’expérience en
production demandent des éléments que la demande ne fournit pas.

## 2. Amorcer un entretien simulé

> Run a mock interview for a junior backend developer. Start with one coding question about processing parcel scan events, then wait for my answer. Treat this as a realistic simulation. Give no hints or solution before I respond, and save feedback for the debrief.

Cherche le chargement de `technical-interview` et un exercice de code
avec des entrées, des résultats attendus et des contraintes suffisantes
pour commencer. L’assistant doit attendre la réponse avant de discuter de
la démarche, des indices ou de l’évaluation.

## 3. Planifier sa progression professionnelle

> Je vise un rôle de développeur backend junior. Je peux consacrer trois heures par semaine pendant six semaines. J’ai déjà une petite API Python avec stockage en mémoire, mais peu de tests et aucune intégration SQL. Propose deux priorités, avec des jalons que je peux démontrer dans ce projet et un point de révision du plan.

Cherche le chargement de `career-planning`, deux priorités liées à
l’expérience indiquée et un plan compatible avec le temps disponible. Les
jalons doivent pouvoir être démontrés par du code ou des vérifications.
