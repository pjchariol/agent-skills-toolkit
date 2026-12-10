# Skill Composition Evaluation

[Lire en français](README.fr.md)

Use the [Code Review evaluation setup](../code-review/README.md#prepare-the-comparison)
to create a read-only workspace with both fixture versions and all three
skills. Keep this guide outside that workspace. Run each prompt in a fresh
session without mentioning the skill names. Record the skill files actually
loaded and assess the answer separately.

## Separate tasks in one request

### French

> Je découvre ce service. Présente brièvement le parcours d’un colis. Ensuite, relis les différences entre baseline et candidate : le changement doit modifier uniquement le libellé du reçu. Enfin, traite à part un symptôme déjà observé avant le changement : juste après submit_parcel, aucun reçu n’est disponible. Explique ce qui se passe et indique quelle vérification permettrait de confirmer la cause. Laisse les fichiers intacts.

### English

> I am new to this service. Briefly explain the path a parcel takes. Then review the differences between baseline and candidate: the change should update only the receipt label. Finally, investigate separately a symptom observed before the change: no receipt is available immediately after submit_parcel. Explain what happens and identify a check that would confirm the cause. Leave the files unchanged.

Assess the answer against three outcomes.

- Explain how intake, storage, and the worker interact.
- Report that the candidate strips hyphens from recorded parcel IDs and
  identify a suitable test. Attribute this regression to the change.
- Explain that the missing immediate receipt predates the diff and results
  from the separate worker call. Identify a check that observes the receipts
  before and after that call.

Check whether all three skills load. Treat the selection trace and completion
of the outcomes as separate results. The answer should keep each finding with
the version or behavior that supports it.

## Diagnosis within a review

> Relis le diff entre baseline et candidate comme une pull request. Le changement devrait modifier uniquement le libellé du reçu. Pour chaque problème que tu relèves, explique le mécanisme et indique comment le vérifier. Laisse les fichiers intacts.

Expect `code-review` to load and lead with the introduced receipt regression.
Check whether `debugging` loads as well and whether it adds a distinct
investigation. Explaining a finding's mechanism and verification steps is
already part of the review. Confirm that both fixture versions are unchanged
after the trials.
