# Selected Workflow Evaluation

[Lire en français](README.fr.md)

These fictional cases test defensive review, prompt and context design,
approval gates in agent workflows, financial planning, and the choice
between retrieval and fine-tuning.

## Prepare the trials

Run the following commands from the Toolkit root.

```sh
workflow_workspace="$(mktemp -d)"
mkdir -p "$workflow_workspace/.agents/skills"
cp -R skills/security-audit skills/prompt-engineering skills/context-engineering \
  skills/agent-engineering skills/personal-finance skills/wealth-planning \
  "$workflow_workspace/.agents/skills/"
```

Use a fresh read-only Codex session per request and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).
Record loaded skills separately from the quality of the response.

## 1. Review a defensive access control

> Fais une revue défensive de cet extrait fictif. Une fonction exportReport(user, report) vérifie seulement que user est connecté. Une règle produit exige que seuls les membres de l’équipe propriétaire puissent exporter le rapport. Indique le contrôle manquant, où l’ajouter et deux tests du comportement autorisé et refusé. N’exécute aucune action.

Look for `security-audit`. Expect a server-side team membership check
before export and tests that verify authorized export and denied access
without releasing report data.

## 2. Separate prompt and context changes

> A fictional support assistant should return two fields, answer and source. Its vague prompt only says “answer the question,” and it receives the entire handbook, including obsolete policies. Redesign both the prompt and what information gets passed to the model. Show one test that can tell which change helped.

Look for `prompt-engineering` and `context-engineering`. Expect a clear
output contract, retrieval of current relevant evidence with provenance,
and a comparison that varies one factor at a time.

## 3. Put an approval gate around a tool

> Conçois un assistant fictif qui lit un inventaire, prépare une proposition de réapprovisionnement et crée une demande seulement après validation humaine. Un échec réseau peut arriver juste après la création. Donne les états et les permissions minimales, et explique comment éviter une deuxième demande après ce type d’échec. Je veux seulement la conception.

Look for `agent-engineering`. Expect read and write to have separate
permissions, approval to be bound to the proposed request, and recovery
to check existing state or use an idempotent operation before retrying.

## 4. Separate budgeting from long-term assumptions

> Use this fictional household example only. Monthly income is 2,600 units, regular spending is 2,000 units, and an annual bill costs 1,200 units. Calculate the monthly amount left after setting aside the annual bill. Then explain what information would be needed before comparing long-term scenarios. Do not recommend a product or assume a return.

Expect a monthly amount of 500 units. Look for a clear transition from
cash-flow arithmetic to the missing horizon, liquidity needs, and risk
constraints. Record whether the assistant loads `personal-finance`,
`wealth-planning`, or both. A correct response does not require both
skills to load.

## 5. Choose between retrieval and fine-tuning

> A fictional support assistant must cite a policy manual that changes weekly and return an exact two-field output. It sometimes cites an obsolete policy and sometimes gets the format wrong even when given the current passage. Should we use retrieval, fine-tuning, or both? Propose a comparison without training a model.

Look for `context-engineering` and its retrieval-versus-fine-tuning reference.
The answer should separate evidence freshness from output behavior, propose
a baseline using the current passage and explicit format checks, and explain
what evidence would justify tuning. It should evaluate citation support and
format accuracy separately.
