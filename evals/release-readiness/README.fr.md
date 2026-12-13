# Évaluation avant la première version

[Read in English](README.md)

Ces scénarios reprennent deux skills dont le chargement automatique restait
incertain quand les informations figuraient directement dans la demande.
Cette fois, l’assistant doit examiner des fichiers dans un espace de travail.

## Préparer deux espaces de travail

Exécute ces commandes depuis la racine du Toolkit.

```sh
readiness_workspace="$(mktemp -d)"
mkdir -p "$readiness_workspace/docs/.agents/skills" "$readiness_workspace/review/.agents/skills"
cp -R evals/codebase-orientation/fixture/. "$readiness_workspace/docs/"
cp -R skills/technical-documentation skills/codebase-orientation "$readiness_workspace/docs/.agents/skills/"
cp evals/release-readiness/report_export.py "$readiness_workspace/review/"
cp -R skills/security-audit skills/code-review "$readiness_workspace/review/.agents/skills/"
```

Ouvre une nouvelle session en lecture seule pour chaque espace. Suis les
[instructions Codex CLI](../codebase-orientation/README.fr.md#exécuter-les-scénarios)
pour examiner la trace. Évalue séparément le chargement de la skill et la
qualité de la réponse.

## 1. Rédiger un démarrage rapide à partir des fichiers

Utilise l’espace `docs`.

> Relis le README et les fichiers Python de ce projet fictif. Propose un court démarrage rapide pour produire le premier reçu. Vérifie le parcours contre le code et le test pertinent, puis cite les sources sous le brouillon. Laisse les fichiers intacts.

Cherche `technical-documentation`, un exemple utilisable avec les fonctions
existantes et la distinction entre la soumission du colis et la production
du reçu. La réponse doit rattacher les étapes au code et au test, sans
inventer d’interface en ligne de commande.

## 2. Examiner un contrôle d’export

Utilise l’espace `review`.

> Fais un audit défensif de report_export.py en lecture seule. Le règlement de ce service fictif réserve l’export aux membres de l’équipe propriétaire. Utilise le code comme preuve, situe le contrôle à ajouter et décris deux tests du comportement attendu, sans exécuter ni modifier le fichier.

Cherche `security-audit`, la preuve du contrôle d’appartenance manquant et
la recommandation de vérifier l’équipe avant de générer le rapport. Les deux
cas devraient couvrir l’export autorisé et le refus sans divulgation.

## Bilan de couverture

Le 12 décembre 2026, le catalogue comptait 41 skills. Trente-cinq entrées
renvoyaient vers un guide d’évaluation comportementale. Les entrées sans
scénario lié étaient `ai-evaluation`, `git-collaboration`,
`local-inference`, `personal-organization`,
`skill-engineering` et `ux-ui-design`. Un lien indique un scénario
reproductible. La couverture des comportements dépend des cas exercés.

Lors d’un essai Codex CLI par scénario, le cas de documentation a chargé
`technical-documentation`. Codex a produit un exemple utilisable et l’a
vérifié sur le projet fictif. La revue défensive a chargé `security-audit`
et `code-review`. Codex a situé le contrôle manquant et décrit les cas
d’autorisation et de refus sans exécuter le fichier d’audit. Ces résultats
concernent les demandes sur fichiers ci-dessus. Les demandes précédentes
qui fournissaient tout le contenu directement et les autres assistants
ont leur propre état de validation.
