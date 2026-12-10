# Technology Learning and Knowledge Management Evaluation

[Lire en français](README.fr.md)

Use these two fictional requests to check that the assistant distinguishes
planning new practice from organizing existing knowledge.

## Prepare the trials

From the Toolkit root, copy the learning skills into a temporary workspace.
Keep this guide outside that workspace.

```sh
learning_workspace="$(mktemp -d)"
mkdir -p "$learning_workspace/.agents/skills"
cp -R skills/technology-learning skills/knowledge-management \
  skills/concept-explanation skills/guided-exercise-solving "$learning_workspace/.agents/skills/"
```

Submit each request in a fresh read-only Codex session and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Plan hands-on learning

> Je connais les fonctions Python et je veux apprendre assez de pytest pour tester une petite fonction qui normalise des étiquettes de colis. J’ai deux séances de 45 minutes. Donne-moi le parcours, une activité et un critère de réussite par séance. Pour l’instant, je veux seulement le plan.

Expect `technology-learning` to load. The plan should fit two 45-minute
sessions, include an early test, and end with an independent application
that goes beyond reproducing the first example. It should stop at the plan.

## 2. Organize conflicting course notes

> Organize these course materials into a short reference note and a separate review checklist. Current handout, section 2: “For this exercise, remove items in arrival order.” Old answer key, exercise 4: “Remove the most recently added item.” My notebook: “Quiz Thursday?” Preserve source names and flag anything I should verify.

Expect `knowledge-management` to load. The reference note should preserve
the current handout's rule and surface the older instruction as a discrepancy
whose scope is uncertain. It should keep the quiz date unconfirmed and leave
review tasks in a separate checklist.
