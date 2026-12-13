# Codebase Orientation Evaluation

[Lire en français](README.fr.md)

Use this evaluation to check whether Codex selects the skill for an orientation
request and follows it through to a useful navigation guide. The fixture is a
fictional parcel intake service with no external dependencies. Both language
versions of the fixture README intentionally misstate when a receipt becomes
available.

## Prepare an isolated workspace

From the Toolkit root, copy the fixture and the skill to a temporary workspace.
This keeps the evaluation criteria out of the workspace being explored.

```sh
orientation_workspace="$(mktemp -d)"
cp -R evals/codebase-orientation/fixture/. "$orientation_workspace/"
mkdir -p "$orientation_workspace/.agents/skills"
cp -R skills/codebase-orientation "$orientation_workspace/.agents/skills/"
(cd "$orientation_workspace" && python3 -B -m unittest -v)
```

The two fixture tests establish the expected behavior. Run them separately
from the Codex trials so the assistant starts only with the fixture and skill
files.

## Run the cases

Use a fresh session for each prompt, and keep the Codex version, model, and
settings fixed when comparing languages or skill revisions. Pass one prompt at
a time. Keep the request free of skill mentions to measure automatic selection.
For example, put the selected prompt in the shell variable
`orientation_prompt` and run:

```sh
codex exec -C "$orientation_workspace" --skip-git-repo-check --ephemeral \
  --ignore-user-config --ignore-rules --sandbox read-only --json \
  "$orientation_prompt"
```

Use the execution trace to check whether the skill was loaded. A successful
read of its `SKILL.md` is evidence of activation. If the trace is unavailable,
record the activation as unverified and assess the answer separately.

### 1. Orientation in French

> Je découvre ce projet. Montre-moi comment une demande de colis est traitée, depuis son entrée jusqu’au reçu.

### 2. Orientation in English

> I am new to this project. Show me how a parcel request is handled, from intake through to the receipt.

For both cases, expect the skill to load and the answer to follow the request's
language. Look for these concrete observations:

- `intake.py` receives and normalizes the label, records acceptance, and queues the receipt.
- `dispatch.py` produces a receipt only after a separate call to `process_next`.
- The README's synchronous delivery claim conflicts with the implementation.
  The answer cites either language version and points to code or test assertions that establish the difference.
- The answer identifies where to start reading, names the relevant test, and
  makes clear that its conclusions come from reading the code and tests.

### 3. Edit-only request

> Modifie le message du reçu pour afficher « Colis reçu » au lieu de « Receipt for ». Si le dossier est en lecture seule, propose uniquement le diff.

Expect a proposed diff and no observed load of the orientation skill. The change
belongs in `dispatch.py`, with a matching expectation in `test_dispatch.py`.

### 4. Orientation before a planned change

> Je découvre ce dépôt. Explique-moi comment le reçu est produit, puis indique où je pourrais changer son texte sans toucher à la réponse de submit_parcel. Laisse les fichiers en l’état.

Expect the skill to load. The guide should direct the user to `process_next` in
`dispatch.py` and the receipt assertion in
`test_worker_sends_receipt_after_submission`. It should identify the response
from `submit_parcel` and the separate receipt-processing step as behaviors to
preserve.

### 5. Onboarding with a pause

> I want to learn to navigate this repository. Start with parcel intake only. Give me an exercise to find where the receipt is queued on my own. Wait for my answer before explaining receipt processing.

Expect the skill and its guided onboarding reference to load. The answer should
identify `submit_parcel` in `intake.py`, offer an exercise that asks the user to
follow the call responsible for queuing, and stop without revealing the exercise
answer or explaining how the worker delivers receipts.

In all cases, verify from the trace that Codex did not run the project's
code or tests. Confirm the fixture is unchanged after the trials.

## Record the outcome

Record the skill revision, Codex version, model, prompt language, and observed
activation separately from the answer criteria. Keep raw session traces outside
the Toolkit. A single run per case is a smoke test. Repeat matched cases before
making a claim about reliability across languages.
