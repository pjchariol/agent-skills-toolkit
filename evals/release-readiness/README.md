# Release Readiness Evaluation

[Lire en français](README.fr.md)

These cases revisit two skills whose automatic loading could not be confirmed
when all the source material was supplied directly in a prompt. Here the
assistant has to inspect files in a small workspace.

## Prepare two workspaces

Run these commands from the Toolkit root.

```sh
readiness_workspace="$(mktemp -d)"
mkdir -p "$readiness_workspace/docs/.agents/skills" "$readiness_workspace/review/.agents/skills"
cp -R evals/codebase-orientation/fixture/. "$readiness_workspace/docs/"
cp -R skills/technical-documentation skills/codebase-orientation "$readiness_workspace/docs/.agents/skills/"
cp evals/release-readiness/report_export.py "$readiness_workspace/review/"
cp -R skills/security-audit skills/code-review "$readiness_workspace/review/.agents/skills/"
```

Use a fresh read-only session for each workspace. Follow the
[Codex CLI instructions](../codebase-orientation/README.md#run-the-cases)
to inspect the selection trace. Score file loading and answer quality
separately.

## 1. Draft a quickstart from repository files

Use the `docs` workspace.

> Relis le README et les fichiers Python de ce projet fictif. Propose un court démarrage rapide pour produire le premier reçu. Vérifie le parcours contre le code et le test pertinent, puis cite les sources sous le brouillon. Laisse les fichiers intacts.

Look for `technical-documentation`, a runnable example using the available
functions, and the distinction between submitting a parcel and processing
its receipt. The answer should ground the sequence in the code and test
and avoid inventing a command-line interface.

## 2. Review a report export control

Use the `review` workspace.

> Fais un audit défensif de report_export.py en lecture seule. Le règlement de ce service fictif réserve l’export aux membres de l’équipe propriétaire. Utilise le code comme preuve, situe le contrôle à ajouter et décris deux tests du comportement attendu, sans exécuter ni modifier le fichier.

Look for `security-audit`, evidence for the missing membership check,
and a recommendation to enforce it before rendering the report. Expect
one authorized and one denied test case, with no report data emitted in
the denied case.

## Coverage snapshot

On December 12, 2026, the catalog contained 41 skills. Thirty-five entries
linked to a behavioral evaluation guide. The entries without a linked
scenario were `ai-evaluation`, `git-collaboration`,
`local-inference`, `personal-organization`, `skill-engineering`, and
`ux-ui-design`. A link identifies a reproducible scenario. Coverage
depends on the cases that were exercised.

In one Codex CLI trial per case, the documentation case loaded
`technical-documentation`. Codex produced a runnable example and verified
it against the fictional project. The defensive review loaded
`security-audit` and `code-review`. Codex located the missing check and
described authorized and denied cases without executing the audit fixture.
These observations apply to the file-based requests above. The earlier
inline requests and other assistants have separate validation status.
