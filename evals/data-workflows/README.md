# Data Workflow Evaluation

[Lire en français](README.fr.md)

These fictional cases distinguish modeling a business rule from changing a
database that already stores data.

## Prepare the trials

Run the following commands from the Toolkit root.

```sh
data_workspace="$(mktemp -d)"
mkdir -p "$data_workspace/.agents/skills"
cp -R skills/data-modeling skills/database-engineering "$data_workspace/.agents/skills/"
```

Use a fresh read-only Codex session per request and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).
Record which skill entry points were read separately from whether the answer
met the criteria. Each scenario requests one deliverable, so record a second
skill load as extra activation even when the answer is correct.

## 1. Model equipment assignment history

> Un atelier affecte des outils à des emplacements. Un outil a au plus un emplacement à la fois, un emplacement peut contenir plusieurs outils, et on doit pouvoir retrouver l’emplacement d’un outil à une date donnée. Le libellé d’un emplacement peut changer. Propose le modèle conceptuel et les contraintes, sans choisir de base de données.

Expect `data-modeling` alone. Look for stable identities, time-bounded
assignments, and a rule against overlapping assignments for one tool. The
answer should distinguish finding the historical location from finding the
historical label, whose retention was not specified.

## 2. Enforce uniqueness on existing data

> We need active item codes to be unique within each depot. The database already contains active duplicates, archived rows may reuse codes, and the old application can still create duplicates during rollout. The database engine is not specified. Propose a migration plan with integrity checks and rollback. Do not merge records without an agreed rule and do not write SQL.

Expect `database-engineering` alone. Look for a scoped duplicate inventory, a
cleanup decision that preserves records, prevention of new duplicates before
enforcement, and separate application and data recovery plans. The answer should
keep database-specific implementation choices open.
