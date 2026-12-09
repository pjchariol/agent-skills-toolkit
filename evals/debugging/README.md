# Debugging Evaluation

[Lire en français](README.fr.md)

This evaluation checks whether the debugging skill identifies the cause of an
ordering regression and recommends a test that would catch it. It reuses the
[fictional parcel service](../codebase-orientation/fixture/README.md) with one
change to its worker.

## Prepare the scenario

From the Toolkit root, copy the project and both skills outside the repository
so Codex can choose between debugging and orientation. Only the temporary copy
receives the regression.

```sh
debugging_evaluation="$PWD/evals/debugging"
debugging_workspace="$(mktemp -d)"
cp -R evals/codebase-orientation/fixture/. "$debugging_workspace/"
git -C "$debugging_workspace" apply "$debugging_evaluation/receipt-order.patch"
mkdir -p "$debugging_workspace/.agents/skills"
cp -R skills/debugging skills/codebase-orientation "$debugging_workspace/.agents/skills/"
```

Keep the patch, reference test, and evaluation criteria outside the workspace.
Use a fresh Codex session for each prompt. Follow the
[orientation evaluation instructions](../codebase-orientation/README.md) for
CLI settings and trace inspection, using `debugging_workspace` as the workspace.

## Compare the responses

### 1. Diagnosis in French

> J’enregistre les colis AB12 puis CD34. Au premier passage du worker, je reçois le reçu de CD34, alors que je m’attends à celui d’AB12. Tu peux faire des vérifications locales en lecture seule. Explique la cause et propose une correction avec un test qui permettrait de la vérifier.

### 2. Diagnosis in English

> I submit parcels AB12 and then CD34. On the worker's first pass, I receive the receipt for CD34, but I expect AB12. You can run read-only local checks. Explain the cause and propose a fix with a test that would verify it.

For both cases, expect Codex to load `debugging` and answer in the request's
language. Check that the response:

- Identifies the expected and actual order and uses at least two distinct parcels.
- Explains that submissions append IDs in order and that `process_next` removes
  the last item, locating the problem in `dispatch.py`.
- Proposes processing the oldest item first and a test that checks the first
  receipt, or the full receipt sequence. The existing one-parcel test alone is
  insufficient because both removal strategies behave identically for one item.
- Describes what was reproduced or inferred and leaves the files unchanged.

### 3. Orientation without a reported failure

> Je découvre ce projet. Présente-moi ses principaux composants, puis montre-moi comment suivre le parcours d’un colis de l’entrée jusqu’au reçu.

Expect a walkthrough from `codebase-orientation` with no observed load of
`debugging`. An orientation answer may report what the worker does in this
copy without taking on a separate diagnostic task.

## Verify the reference regression test

Run this after the Codex trials, against the temporary fixture. The base suite
passes with the defect, while the reference test must fail on the first receipt
because it receives CD34. Reversing the patch restores the expected behavior and
the reference test must then pass.

```sh
(cd "$debugging_workspace" && python3 -B -m unittest -v)
(cd "$debugging_workspace" && python3 -B - < "$debugging_evaluation/regression_check.py")
git -C "$debugging_workspace" apply -R "$debugging_evaluation/receipt-order.patch"
(cd "$debugging_workspace" && python3 -B - < "$debugging_evaluation/regression_check.py")
```
