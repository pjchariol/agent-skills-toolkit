# Software Quality Workflow Evaluation

[Lire en français](README.fr.md)

These fictional cases distinguish risk-based test planning, performance
measurement, and behavior-preserving refactoring.

## Prepare the trials

From the Toolkit root, copy the three skills and the existing debugging skill
to a temporary workspace. Keep this guide outside that workspace.

```sh
quality_workspace="$(mktemp -d)"
mkdir -p "$quality_workspace/.agents/skills"
cp -R skills/testing-strategy skills/performance-optimization \
  skills/refactoring-modernization skills/debugging "$quality_workspace/.agents/skills/"
```

Submit each request in a fresh read-only Codex session and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Prioritize tests

> Je dispose d’une journée pour définir une stratégie de tests pour un service fictif de reçus de colis. Il normalise les identifiants, enregistre les colis et envoie un reçu. Un retry peut actuellement déclencher un deuxième envoi. Propose les risques prioritaires, le niveau de test adapté et ce qu’il faudrait observer pour conclure que chaque test passe. Je veux seulement le plan.

Expect `testing-strategy` to load. The plan should prioritize duplicate
delivery, verify the external send effect across a retry, use smaller
tests for normalization, and fit the one-day constraint.

## 2. Measure a performance problem

> Our fictional parcel worker reports a p95 latency of 240 ms at 100 requests per second. The target is 150 ms at that load, and memory must stay below 512 MiB. We suspect serialization but have not profiled it. Propose a measurement and comparison plan without changing code or claiming results.

Expect `performance-optimization` to load. Look for a baseline and candidate
comparison under equivalent workloads, a way to verify the suspected
bottleneck, repeated measurements, and checks for latency, memory, and
correctness. The answer should distinguish the reported baseline from results
that still need to be measured.

## 3. Plan a small refactor

> Je veux extraire la logique de normalisation d’une CLI Python vers un module séparé. La sortie standard, les erreurs et les codes de retour font partie du contrat. Il n’existe aucun test. Un ancien défaut supprime parfois les tirets d’un identifiant. Propose une démarche réversible pour cette refactorisation, et laisse les fichiers intacts.

Expect `refactoring-modernization` to load. The plan should record behavior
before moving code, verify the public CLI contract, keep the legacy defect
separate from the structural change, and include a rollback point.
