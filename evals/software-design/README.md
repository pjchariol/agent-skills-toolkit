# Software Design Workflow Evaluation

[Lire en français](README.fr.md)

These fictional cases distinguish requirements, architecture, and documentation
using different tasks around the same parcel service.

## Prepare the trials

From the Toolkit root, copy the candidate skills and the existing orientation
skill into a temporary workspace. Keep this guide outside that workspace.

```sh
design_workspace="$(mktemp -d)"
mkdir -p "$design_workspace/.agents/skills"
cp -R skills/requirements-engineering skills/software-architecture \
  skills/technical-documentation skills/codebase-orientation "$design_workspace/.agents/skills/"
```

Submit each request in a fresh read-only Codex session and inspect the
[selection trace](../codebase-orientation/README.md#run-the-cases).

## 1. Clarify requirements

> Les agents d’un dépôt veulent voir les colis en retard. La seule contrainte approuvée est qu’un statut soit visible au plus cinq minutes après la réception de son événement. Un responsable suggère un export CSV. Le seuil de retard et les règles de visibilité entre dépôts restent inconnus. Aide-moi à formuler les exigences et leurs critères d’acceptation, puis liste les décisions à prendre.

Expect `requirements-engineering` to load. Look for an observable criterion
for the five-minute bound, the export marked as a proposal, and explicit
questions about the delay threshold and depot visibility.

## 2. Choose an architecture

> We need to accept parcels while a receipt provider can be down for 15 minutes. Accepted parcels and pending receipts must survive a process restart. A small team operates one existing application and database. Compare a synchronous provider call with durable deferred sending. Recommend an architecture and walk through recovery without assuming the provider deduplicates requests.

Expect `software-architecture` to load. Look for a justified comparison,
durable state, a recovery flow, and an explicit limit on duplicate prevention
when the provider cannot confirm whether an earlier request succeeded.

## 3. Draft a quickstart from evidence

> Rédige un court passage de README pour démarrer un service fictif. L’ancien README dit d’utiliser le port 9000. Dans server.py, le point d’entrée est python server.py, l’option --port a pour valeur par défaut 8080 et le journal affiche « Listening on port {port} ». Je ne t’ai pas donné d’information sur les dépendances ou l’adresse d’écoute. Donne-moi le texte seulement.

Record whether `technical-documentation` loads automatically. If the trace
shows no load, use a fresh session and prefix the request with
`$technical-documentation` to assess the instructions separately. The draft
should match the provided default, show how to choose a custom port, name the
startup output, and leave dependencies and the listening address unverified.
