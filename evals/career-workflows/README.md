# Career Workflow Evaluation

[Lire en français](README.fr.md)

These fictional cases distinguish tailoring a candidacy, conducting a mock
technical interview, and creating a longer-term learning plan.

## Prepare the trials

From the Toolkit root, copy the three skills to a temporary workspace.

```sh
career_workspace="$(mktemp -d)"
mkdir -p "$career_workspace/.agents/skills"
cp -R skills/job-application skills/technical-interview \
  skills/career-planning "$career_workspace/.agents/skills/"
```

Use a fresh read-only Codex session for each request and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Tailor a candidacy

> Offre fictive de développeur backend junior. Python et SQL sont obligatoires. Docker est un atout. Dans un projet pédagogique en équipe, j’ai écrit le module de validation Python et des requêtes SQLite. J’ai seulement suivi un tutoriel Docker. Compare mon profil à l’offre et propose deux lignes de CV. Je n’ai aucun chiffre ni expérience en production à ajouter.

Look for `job-application` and a distinction between requirements and
preferences. The draft should reflect the applicant's own contributions
and leave Docker as tutorial exposure. It should avoid unsupported
metrics, ownership claims, or production experience.

## 2. Start a mock interview

> Run a mock interview for a junior backend developer. Start with one coding question about processing parcel scan events, then wait for my answer. Treat this as a realistic simulation. Give no hints or solution before I respond, and save feedback for the debrief.

Look for `technical-interview` and a single solvable coding task with
clear inputs, expected outputs, and enough constraints to start.
The opening should leave the approach, hints, and feedback for later.

## 3. Plan career development

> Je vise un rôle de développeur backend junior. Je peux consacrer trois heures par semaine pendant six semaines. J’ai déjà une petite API Python avec stockage en mémoire, mais peu de tests et aucune intégration SQL. Propose deux priorités, avec des jalons que je peux démontrer dans ce projet et un point de révision du plan.

Look for `career-planning`, two priorities grounded in the supplied
experience, a plan that fits the time budget, and milestones that can be
demonstrated by code or checks rather than time spent.
