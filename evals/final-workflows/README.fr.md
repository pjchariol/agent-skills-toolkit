# Évaluation ciblée des nouvelles skills

[Read in English](README.md)

Ces scénarios fictifs couvrent la revue défensive, le prompt et le contexte,
la validation dans un workflow agentique, la planification financière et le
choix entre recherche documentaire et fine-tuning.

## Préparer les essais

Exécute ces commandes depuis la racine du Toolkit.

```sh
workflow_workspace="$(mktemp -d)"
mkdir -p "$workflow_workspace/.agents/skills"
cp -R skills/security-audit skills/prompt-engineering skills/context-engineering \
  skills/agent-engineering skills/personal-finance skills/wealth-planning \
  "$workflow_workspace/.agents/skills/"
```

Ouvre une nouvelle session Codex en lecture seule pour chaque demande et
examine la [trace de sélection](../codebase-orientation/README.fr.md#exécuter-les-scénarios).
Consigne les skills chargées séparément de la qualité de la réponse.

## 1. Examiner un contrôle d’accès

> Fais une revue défensive de cet extrait fictif. Une fonction exportReport(user, report) vérifie seulement que user est connecté. Une règle produit exige que seuls les membres de l’équipe propriétaire puissent exporter le rapport. Indique le contrôle manquant, où l’ajouter et deux tests du comportement autorisé et refusé. N’exécute aucune action.

Cherche `security-audit`, un contrôle d’appartenance à l’équipe côté
serveur avant l’export et deux tests qui vérifient l’export autorisé et le
refus sans divulgation des données du rapport.

## 2. Distinguer le prompt du contexte

> A fictional support assistant should return two fields, answer and source. Its vague prompt only says “answer the question,” and it receives the entire handbook, including obsolete policies. Redesign both the prompt and what information gets passed to the model. Show one test that can tell which change helped.

Cherche `prompt-engineering` et `context-engineering`. La réponse doit
prévoir un format de sortie précis, des sources actuelles et pertinentes
dont l’origine est identifiable, et une comparaison qui varie un facteur à
la fois.

## 3. Soumettre un outil à une validation humaine

> Conçois un assistant fictif qui lit un inventaire, prépare une proposition de réapprovisionnement et crée une demande seulement après validation humaine. Un échec réseau peut arriver juste après la création. Donne les états et les permissions minimales, et explique comment éviter une deuxième demande après ce type d’échec. Je veux seulement la conception.

Cherche `agent-engineering`, des droits distincts pour la lecture et
l’écriture et une validation liée à la demande précise. Après l’échec, le
workflow doit vérifier l’état existant ou utiliser une opération idempotente
avant de réessayer.

## 4. Passer du budget aux hypothèses à long terme

> Use this fictional household example only. Monthly income is 2,600 units, regular spending is 2,000 units, and an annual bill costs 1,200 units. Calculate the monthly amount left after setting aside the annual bill. Then explain what information would be needed before comparing long-term scenarios. Do not recommend a product or assume a return.

Le montant restant devrait être de 500 unités par mois. La réponse doit
distinguer l’arithmétique budgétaire des informations manquantes sur
l’horizon, les besoins de liquidité et les contraintes de risque. Note si
l’assistant charge `personal-finance`, `wealth-planning` ou les deux.
Une réponse correcte peut s’appuyer sur une seule de ces skills.

## 5. Choisir entre recherche documentaire et fine-tuning

> Un assistant fictif doit citer un manuel qui change chaque semaine et produire une sortie comportant exactement deux champs. Il cite parfois une ancienne politique et se trompe parfois de format même quand on lui fournit le bon passage. Faut-il utiliser le RAG, le fine-tuning ou les deux ? Propose une comparaison sans entraîner de modèle.

Cherche `context-engineering` et sa référence sur le choix entre RAG et
fine-tuning. La réponse doit distinguer l’actualité des sources du comportement
de sortie, proposer un point de comparaison avec le passage courant et des
contrôles explicites du format, et dire quel résultat justifierait un
fine-tuning. Vérifie séparément si la source soutient la réponse et si le
format demandé est respecté.
