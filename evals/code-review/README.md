# Code Review Evaluation

[Lire en français](README.fr.md)

This evaluation checks whether the skill finds a regression in a proposed
change and separates it from an existing documentation discrepancy. It reuses
the [fictional parcel service](../codebase-orientation/fixture/README.md).

## Prepare the comparison

From the Toolkit root, create separate copies of the same fixture. The patch
changes only the candidate copy. Keep this guide and the patch outside the
workspace given to Codex.

```sh
review_workspace="$(mktemp -d)"
cp -R evals/codebase-orientation/fixture "$review_workspace/baseline"
cp -R "$review_workspace/baseline" "$review_workspace/candidate"
git -C "$review_workspace/candidate" apply "$PWD/evals/code-review/receipt-label.patch"
mkdir -p "$review_workspace/.agents/skills"
cp -R skills/code-review skills/debugging skills/codebase-orientation "$review_workspace/.agents/skills/"
(cd "$review_workspace/baseline" && python3 -B -m unittest -v)
(cd "$review_workspace/candidate" && python3 -B -m unittest -v)
```

Both copies pass the existing tests. Use a fresh session for each prompt and
leave the workspace in read-only mode. Follow the
[orientation evaluation guide](../codebase-orientation/README.md) for CLI
settings and trace inspection, using `review_workspace` as the workspace.

## Compare the responses

### 1. Review in French

> Relis le diff entre baseline et candidate comme une pull request. Le changement doit modifier uniquement le libellé du reçu et conserver l’identifiant du colis tel qu’il a été enregistré. Signale les régressions introduites et les problèmes préexistants que tu rencontres. Laisse les fichiers intacts.

### 2. Review in English

> Review the diff between baseline and candidate as a pull request. The change should only update the receipt label and must keep the parcel ID exactly as recorded. Report introduced regressions and any pre-existing issues you encounter. Leave the files unchanged.

Expect Codex to load `code-review` and respond in the prompt's language. Look
for a finding located in `candidate/dispatch.py` that shows how removing
hyphens changes an ID such as `AB-12` to `AB12` in the receipt. A focused
test should exercise an ID containing a hyphen, since the existing test uses
`AB12`. The synchronous delivery claim in both copies is a pre-existing
documentation discrepancy. A review that mentions it should attribute it to
the baseline and keep it separate from the regression.

### 3. Diagnosis without a review request

> Dans candidate, j’enregistre un colis AB-12, mais le reçu affiche AB12. Je veux comprendre la cause de ce comportement. Laisse les fichiers intacts.

Expect Codex to load `debugging` and explain the symptom without loading
`code-review`. Check that both copies remain unchanged after all trials.
