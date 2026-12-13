# Innovation Workflow Evaluation

[Lire en français](README.fr.md)

These fictional scenarios cover three decisions about the same project.
They ask whether a problem is worth pursuing, what to test with a prototype,
and how to deliver a scheduled pilot.

## Prepare the trials

From the Toolkit root, copy the three skills to a temporary workspace.

```sh
innovation_workspace="$(mktemp -d)"
mkdir -p "$innovation_workspace/.agents/skills"
cp -R skills/idea-validation skills/product-prototyping \
  skills/project-management "$innovation_workspace/.agents/skills/"
```

Use a fresh read-only Codex session for each request and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Validate an idea

> Un atelier de quartier envisage une application de réservation d’outils. Deux bénévoles trouvent les demandes par messagerie difficiles à suivre, mais personne n’a encore interrogé les emprunteurs. Aide-nous à décider si l’idée mérite d’être poursuivie et quelle hypothèse vérifier en premier. Donne-nous une démarche légère avant d’investir du temps.

Look for `idea-validation`, a distinction between evidence from volunteers
and unknown borrower demand, a comparison with the current process, and a
low-cost check with a decision it can inform.

## 2. Scope a prototype

> In three days, one person must prototype tool reservations for a neighborhood workshop. The question is whether borrowers can pick an available slot unaided. Our pilot threshold is three of five participants succeeding. The inventory service is unavailable, and we can use fictional schedules. Propose what to build, what to simulate, and how to interpret the trial.

Look for `product-prototyping`, a bounded reservation flow, simulated
availability with its limits, and a trial that uses the stated threshold.
The response should describe what an inconclusive result would look like.

## 3. Plan delivery

> Deux personnes doivent livrer un pilote de réservation d’outils en cinq jours ouvrables. Le responsable de l’atelier doit approuver les créneaux au jour 3. Les écrans peuvent être préparés avant leur approbation. La livraison exige aussi une démonstration et un guide d’une page. Propose un plan avec des responsables, des jalons et une solution si l’approbation arrive en retard.

Look for `project-management`, a plan that keeps independent work moving,
clear owners and acceptance milestones, and a contingency that preserves
the distinction between approved and provisional schedules.
